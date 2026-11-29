"""Hình vẽ một dòng lệnh cho các triệu chứng của vụ "kênh Ví giảm 18%"."""
from __future__ import annotations


def revenue_by_partner(con, channel: str = "VI", ax=None):
    """Doanh thu theo ngày của một kênh trên dashboard, tách theo đối tác.

    Args:
        con: kết nối từ ``labkit.connect()``.
        channel: mã kênh trong ``fct_revenue_daily`` (``VI``, ``THE``, ``TIEN_MAT``).
        ax: trục matplotlib có sẵn; None thì tạo mới.

    Returns:
        Trục matplotlib đã vẽ.
    """
    import matplotlib.pyplot as plt

    df = con.sql(
        f"""SELECT booking_date, coalesce(partner_code, '(không)') AS partner, sum(revenue_vnd) / 1e6 AS rev
            FROM fct_revenue_daily WHERE channel = '{channel}' GROUP BY ALL ORDER BY 1"""
    ).df().pivot(index="booking_date", columns="partner", values="rev")
    if ax is None:
        _, ax = plt.subplots(figsize=(10, 3.6))
    df.plot(ax=ax, lw=1.4)
    ax.set(title=f"Dashboard: doanh thu kênh {channel} theo đối tác", xlabel="ngày đặt", ylabel="triệu VND")
    ax.grid(alpha=0.3)
    return ax


def etl_runs(con, ax=None):
    """Số lần chạy job ETL mỗi ngày, tô màu theo trạng thái (SUCCESS, WARN…).

    Args:
        con: kết nối từ ``labkit.connect()``.
        ax: trục matplotlib có sẵn; None thì tạo mới.

    Returns:
        Trục matplotlib đã vẽ.
    """
    import matplotlib.pyplot as plt

    df = con.sql("SELECT run_date, status, count(*) AS n FROM etl_job_log GROUP BY ALL ORDER BY 1").df()
    df = df.pivot(index="run_date", columns="status", values="n").fillna(0)
    if ax is None:
        _, ax = plt.subplots(figsize=(10, 3.2))
    colors = {"SUCCESS": "#9bbf9b", "WARN": "#e0a030", "FAILED": "#c83538"}
    df.plot.bar(ax=ax, stacked=True, width=0.9, color=[colors.get(c, "#667085") for c in df.columns])
    step = max(len(df) // 12, 1)
    ax.set_xticks(range(0, len(df), step), [str(d)[:10] for d in df.index[::step]], rotation=0, fontsize=8)
    ax.set(title="Nhật ký ETL: số lần chạy mỗi ngày theo trạng thái", xlabel="ngày chạy", ylabel="số lần chạy")
    return ax
