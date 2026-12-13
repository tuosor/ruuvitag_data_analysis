# Import relevant libraries.
import pandas as pd
import os


# Find RuuviTag files from specified folder.
data_folder_path = '<your_folder_path_here>'
csv_files = []
for root, dirnames, filenames in os.walk(data_folder_path):
    for filename in filenames:
        if filename.endswith('.csv'):
            csv_files.append(os.path.join(root, filename))


# Print found files
print('Found files: ' + str(csv_files))


# Generate common dataframe
union_df = None
for csv_file in csv_files:
    df = pd.read_csv(csv_file, sep=',',index_col=0,header='infer',encoding='utf-8')
    # Replace degree symbols and Finnish letters.
    df.columns = (df.columns.str.normalize('NFKD')
                        .str.encode('ascii', errors='ignore')
                        .to_series()
                        .str.decode('utf-8'))
    if union_df is None:
        union_df = df
    else:
        # Find if overlap exists, delete from indices that overlap.
        union_df_ind_set, df_ind_set = set(union_df.index), set(df.index)
        diff_df_ind_set = df_ind_set.difference(union_df_ind_set)
        df = df.loc[list(diff_df_ind_set)]
        union_df = pd.concat([union_df,df])


# Print head and tail
print(union_df.head())
print(union_df.tail())


# Find min and max weather readings for each day
min_df = pd.DataFrame(columns=union_df.columns)
max_df = pd.DataFrame(columns=union_df.columns)

union_df['date'] =  pd.to_datetime(union_df.index)
union_df['date'] = union_df['date'].dt.date
grouped = union_df.groupby('date').groups
for key in grouped:
    sub_df = union_df.loc[grouped[key]]
    min_ser = sub_df.min(axis=0)
    max_ser = sub_df.max(axis=0)
    min_df.loc[key] = min_ser
    max_df.loc[key] = max_ser


# Selected columns to print
cols_to_print = ['Lampotila (C)','Suht. ilmankosteus (%)','Ilmanpaine (Pa)','Paristo (V)']

print('Minimum values: ')
print(min_df[cols_to_print].to_string())
print('--------------------')

print('Maximum values: ')
print(max_df[cols_to_print].to_string())
print('--------------------')

