"""A fictional order screen and two reports. Run with Python 3."""


class Orders:
    def __init__(self):
        self.saved = []
        self.snapshot = ()

    def save(self, order_id):
        self.saved.append(order_id)

    def screen_rows(self):
        return tuple(self.saved)

    def refresh_reports(self):
        self.snapshot = tuple(self.saved)

    def csv_rows(self):
        return self.snapshot

    def pdf_rows(self):
        return self.snapshot


def show(label, orders):
    print(label)
    print("  Screen", orders.screen_rows())
    print("  CSV   ", orders.csv_rows())
    print("  PDF   ", orders.pdf_rows())


def run_demo():
    orders = Orders()
    orders.save(101)
    orders.refresh_reports()
    orders.save(102)
    show("After saving 102", orders)
    assert orders.screen_rows() == (101, 102)
    assert orders.csv_rows() == orders.pdf_rows() == (101,)

    orders.refresh_reports()
    show("After refreshing reports", orders)
    assert orders.csv_rows() == orders.pdf_rows() == (101, 102)


if __name__ == "__main__":
    run_demo()
