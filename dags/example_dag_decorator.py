
from airflow.sdk import dag, task
from pendulum import datetime


@dag(
    dag_id="teste_dag",
    description="DAG simples para validar o Airflow",
    start_date=datetime(2026, 12, 29),
    schedule=None,
    catchup=False,
    tags=["teste"],
)
def teste_dag():

    @task
    def iniciar():
        print("Airflow funcionando!")
        return "DAG carregada com sucesso."

    @task
    def finalizar(mensagem: str):
        print(mensagem)

    resultado = iniciar()
    finalizar(resultado)


teste_dag()
