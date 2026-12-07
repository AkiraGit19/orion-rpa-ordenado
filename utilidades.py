def reintentar_hasta_lograrlo(*acciones):
    """Repite las acciones hasta que todas funcionen (como los while True / try / except del original)."""
    while True:
        try:
            resultado = None
            for accion in acciones:
                resultado = accion()
            return resultado
        except:  # noqa: E722
            pass
