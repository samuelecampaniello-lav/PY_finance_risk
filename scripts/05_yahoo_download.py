"""
DOWNLOAD HISTORICAL PRICES
Downloads the daily (closing) prices of some indices from Yahoo Finance.
It keeps only the days when all of them were traded, and writes them in INPUT_DATA.
The file can then be read with Portfolio.from_file(...).

Run from root with:  make run PROG=05_yahoo_download
"""
import yfinance as yf
import mylib as SC

def main() -> None:

    # Ask the ticker of the index to terminal
    # tickers = input("Write the ticker of the index of your interest")

    # Assign values to variables (symbols are on yahoo finance)
    tickers  = ["^GSPC", "VBMFX", "GC=F"] 
    start    = "2001-03-27"
    end      = "2026-03-28"
    filename = "indices_2001_2026"

    # Download the data: for each Open / High / Low / Close / Volume
    data = yf.download(tickers, start=start, end=end, auto_adjust=True, progress=False, threads=False)

    # Stop if nothing arrived (download() may hide errors)
    if data is None or data.empty:
        raise RuntimeError("No data downloaded: check the symbols or try again later")

    # Keep only the closing prices
    closes = data["Close"]

    # Stop saying which symbols failed (download() only prints the errors)
    missing = [t for t in tickers if t not in closes.columns or closes[t].isna().all()]
    if missing:
        raise RuntimeError(f"No data for: {', '.join(missing)}")

    # Columns in the order given, and only the days when all markets were open
    closes = closes[tickers].dropna()

    # Write the .csv, one column per index and no dates
    path = SC.INPUT_DATA / (filename + ".csv")
    path.parent.mkdir(parents=True, exist_ok=True)
    closes.to_csv(path, index=False)

    # Report what was saved
    print(f"{len(closes)} days of {len(tickers)} indices, from {closes.index[0].date()} to {closes.index[-1].date()}")
    print(f"Saved in {path}")


# These lines ensure the main function, as defined above, is run when the program is called
if __name__ == "__main__":
    main()