from crewai.tools import tool
import yfinance as yf

@tool("Hisse Verisi Cekici")
def get_stock_data(ticker: str) -> str:
    """
    Girilen hisse sembolünün (ör. THYAO.IS veya AAPL) güncel fiyatını ve F/K oranını çeker.
    Bu araç, piyasa verilerini analiz etmek için kullanılır.
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        # Güncel fiyatı ve F/K oranını güvenli bir şekilde alıyoruz
        price = info.get("currentPrice", info.get("regularMarketPrice", "Bilinmiyor"))
        pe_ratio = info.get("trailingPE", "Bilinmiyor")
        currency = info.get("currency", "Bilinmiyor")
        
        return f"{ticker} Hissesi -> Güncel Fiyat: {price} {currency} | F/K Oranı: {pe_ratio}"
    except Exception as e:
        return f"Veri çekilirken hata oluştu: {str(e)}"