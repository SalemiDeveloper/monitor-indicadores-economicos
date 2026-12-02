import time

from src.run_extraction import main as extract
from src.run_validation import main as validate
from src.run_transform import main as transform
from src.run_load import main as load
from src.run_analytics import main as analyze
from src.run_charts import generate_all_charts

from src.utils.logger import get_logger


logger = get_logger("pipeline")


def main():
    steps = [
        ("EXTRAÇÃO", extract),
        ("VALIDAÇÃO", validate),
        ("TRANSFORMAÇÃO", transform),
        ("CARGA NO BANCO", load),
        ("ANÁLISES", analyze),
        ("VISUALIZAÇÃO", generate_all_charts)
    ]

    pipeline_start = time.perf_counter()

    logger.info("Iniciando pipeline de indicadores econômicos.")

    for step_name, function in steps:
        step_start = time.perf_counter()

        logger.info("Iniciando etapa: %s", step_name)

        try:
            function()

            elapsed_time = time.perf_counter() - step_start

            logger.info(
                "Etapa concluída: %s | Tempo: %.2f segundos",
                step_name,
                elapsed_time
            )

        except Exception:
            logger.exception("Erro durante a etapa: %s", step_name)
            raise

    total_time = time.perf_counter() - pipeline_start

    logger.info(
        "Pipeline concluído com sucesso | Tempo total: %.2f segundos",
        total_time
    )


if __name__ == "__main__":
    main()