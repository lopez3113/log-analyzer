from parser import parse_logs

if __name__ == "__main__":
    df = parse_logs()

    df.to_csv("data/processed/logs.csv", index=False)

    print(f"Total entries: {len(df)}")
    print(f"INFO count: {(df['level'] == 'INFO').sum()}")
    print(f"WARNING count: {(df['level'] == 'WARNING').sum()}")
    print(f"ERROR count: {(df['level'] == 'ERROR').sum()}")

    print(df)