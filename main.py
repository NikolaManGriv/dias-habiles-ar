from datetime import date

import streamlit as st

from constants import MAX_DAY, MIN_DAY, PROVINCES, YEAR
from exceptions import StartDateIsHolidayError, YearNotAvailableError
from functions import calculate, is_weekday
from style import STYLE


def main():
    st.title("Cálculo de fecha de finalización trámite")
    st.caption("Ingresa la fecha en la que iniciaste el trámite, "
            "el plazo que te dieron hasta que se complete"
            "la provincia en la que realizaste el trámite"
            " y averigua cuándo se cumplen esos días hábiles.")

    st.caption("Esta aplicacion no requiere ni tu DNI, ni tu ubicación exacta."
            "Nada de la información provista se almacena o puede ser usada"
            " para individualizar a un ciudadano.")

    start_date = st.date_input(
        "Día de inicio del trámite",
        value=date(YEAR, 1, 1),
        min_value=date(YEAR, 1, 1),
        max_value=date(YEAR, 12, 31),
    )
    business_days = st.number_input(
        "Cantidad de dias hábiles hasta completar",
        step=1,
        value=1,
    )
    province = st.selectbox(
        "Provincia",
        PROVINCES.keys(),
        index=list(PROVINCES).index("Jujuy"),
    )

    if st.button("Calcular"):
        if not isinstance(business_days, int) or (business_days <= 0):
            st.error("Debes introducir un número y debe ser al menos el 1")
        elif not MIN_DAY < business_days < MAX_DAY:
            st.error(f"La cantidad de días debe ser mayor que {MIN_DAY} y menor que {MAX_DAY}")
        elif not is_weekday(start_date):
            st.error("El dia de inicio del trámite no puede ser fin de semana")
        else:
            try:
                with st.spinner("Calculando..."):
                    end_date = calculate(start_date, business_days, province)
            except StartDateIsHolidayError:
                st.error("El dia de inicio del trámite no puede ser feriado ni día no laborable")
            except YearNotAvailableError as error:
                st.error(f"No hay datos de feriados para el año {error.args[0]}")
            else:
                st.success(f"El trámite finaliza el {end_date:%d/%m/%Y}")

    st.divider()
    st.caption(
        "Datos de feriados: [calendariosnacionales.com](https://calendariosnacionales.com) "
        "y la librería [holidays](https://pypi.org/project/holidays/)"
    )
    st.caption(
        "Tomar esta fecha con cuidado: es tentativa debido a que algunas (pocas) fechas "
        "de feriados locales no son"
        " accesibles automáticamente. "
        "Verificá los feriados con la fuente oficial de tu provincia."
    )


    css = STYLE 
    TAG = "style"
    st.markdown(f"<{TAG}>{css}</{TAG}>", unsafe_allow_html=True)


if __name__ == "__main__":
    main()
