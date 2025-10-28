from src.client_dataframe import DataFrame

if __name__ == '__main__':
    (
        DataFrame(5)
            .sum(55)
            .minus(5)
            .times(2)
            .divide(1)
            .sum(155)
            .sum(-124)
            .times(5)
            .show()
    )
