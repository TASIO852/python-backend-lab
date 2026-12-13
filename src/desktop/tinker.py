import gspread
# from google.colab import auth
from google.auth import default
import pandas as pd
from google.cloud import bigquery
import tkinter as tk
from tkinter import messagebox

def authenticate_google_services():
    """
    Autentica e retorna os clientes para os serviços do Google Cloud e Google Sheets.
    """
    # auth.authenticate_user()
    credentials, _ = default()
    gsheet_client = gspread.authorize(credentials)
    bq_client = bigquery.Client(credentials=credentials, project=PROJECT_ID)
    return gsheet_client, bq_client

def get_data_from_gsheets(gsheet_client, spreadsheet_name):
    """
    Carrega dados de uma planilha do Google Sheets em um DataFrame.
    """
    spreadsheet = gsheet_client.open(spreadsheet_name)
    worksheet = spreadsheet.sheet1
    values = worksheet.get_all_values()

    if values and isinstance(values[0], list):
        headers = values[0]
        data = values[1:]
        return pd.DataFrame(data, columns=headers)
    else:
        raise ValueError("A primeira linha da planilha não contém cabeçalhos.")

def get_data_from_bigquery(bq_client, sql_query):
    """
    Executa uma consulta SQL no BigQuery e retorna os resultados em um DataFrame.
    """
    query_job = bq_client.query(sql_query)
    return query_job.to_dataframe()

def validate_data_types_and_structure(df1, df2):
    """
    Valida se dois DataFrames têm a mesma tipagem e estrutura.
    """
    return df1.dtypes.equals(df2.dtypes)

def validate_statistics(df1, df2):
    """
    Valida se as estatísticas descritivas de dois DataFrames são iguais.
    """
    return df1.describe().equals(df2.describe())

def validate_primary_key(df1, df2, primary_key_column, key_value):
    """
    Valida se um valor de chave primária é único e está presente em ambos os DataFrames.
    """
    exists_in_df1 = key_value in df1[primary_key_column].values
    exists_in_df2 = key_value in df2[primary_key_column].values
    unique_in_df1 = df1[primary_key_column].is_unique
    unique_in_df2 = df2[primary_key_column].is_unique

    return exists_in_df1, exists_in_df2, unique_in_df1, unique_in_df2

def validate_volumetry(df1, df2):
    """
    Valida se dois DataFrames têm o mesmo número de linhas.
    """
    return len(df1) == len(df2)

def validate_column_count(df1, df2):
    """
    Valida se dois DataFrames têm o mesmo número de colunas.
    """
    return df1.shape[1] == df2.shape[1]

def validate_row_count(df1, df2):
    """
    Valida se dois DataFrames têm o mesmo número de linhas.
    """
    return df1.shape[0] == df2.shape[0]

def authenticate_and_load_data():
    # Autentica e carrega dados
    try:
        gsheet_client, bq_client = authenticate_google_services()
        df_file = get_data_from_gsheets(gsheet_client, entry_spreadsheet_name.get())
        df_bigquery = get_data_from_bigquery(bq_client, entry_sql_query.get())

        messagebox.showinfo("Validação", "Dados carregados com sucesso.")

        print("Validação de Tipagem e Estrutura:", validate_data_types_and_structure(df_bigquery, df_file))
        print("Validação Estatística:", validate_statistics(df_bigquery, df_file))

        # Solicitar entrada do usuário
        primary_key_column = entry_primary_key_column.get()
        key_value = entry_key_value.get()
        result = validate_primary_key(df_bigquery, df_file, primary_key_column, key_value)
        print("Existe na Tabela do BigQuery:", result[0])
        print("Existe na Tabela file:", result[1])
        print("É única na Tabela do BigQuery:", result[2])
        print("É única na Tabela file:", result[3])

        print("Validação de Volumetria:", validate_volumetry(df_bigquery, df_file))
        print("Validação de Número de Colunas:", validate_column_count(df_bigquery, df_file))
        print("Validação de Número de Linhas:", validate_row_count(df_bigquery, df_file))

    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro: {e}")

# Configurações iniciais
PROJECT_ID = 'sandbox-operacoes-logistica'

# Cria a janela principal
window = tk.Tk()
window.title("Validador de Dados")

# Cria e posiciona os elementos da interface
tk.Label(window, text="Project ID").grid(row=0)
entry_project_id = tk.Entry(window)
entry_project_id.grid(row=0, column=1)

tk.Label(window, text="Spreadsheet Name").grid(row=1)
entry_spreadsheet_name = tk.Entry(window)
entry_spreadsheet_name.grid(row=1, column=1)

tk.Label(window, text="SQL Query").grid(row=2)
entry_sql_query = tk.Entry(window)
entry_sql_query.grid(row=2, column=1)

tk.Label(window, text="Chave Primária").grid(row=3)
entry_primary_key_column = tk.Entry(window)
entry_primary_key_column.grid(row=3, column=1)

tk.Label(window, text="Valor da Chave Primária").grid(row=4)
entry_key_value = tk.Entry(window)
entry_key_value.grid(row=4, column=1)

tk.Button(window, text="Autenticar e Carregar Dados", command=authenticate_and_load_data).grid(row=5, columnspan=2)

# Inicia a interface
window.mainloop()
