from frontend.app_ui import ScraperApp
from backend.scraper import fetch_web_page
from backend.database import save_log
from ai_engine.ollama_client import extract_relevant_data


def handle_pipeline_execution(url, query):
    """
    Orchestrates the sequence: Scrape -> LLM Inference -> SQL Insertion.
    This is now called by the UI's background thread, so it won't freeze the app!
    """

    app.status_label.configure(text="● Fetching webpage...", foreground="#a0a0b2")  # TEXT_MUTED
    raw_html_text = fetch_web_page(url)

    if not raw_html_text:
        raise Exception("Failed to fetch text data from target URL. Check the link or your connection.")


    app.status_label.configure(text="● AI Engine analyzing data...", foreground="#7c5cff")  # ACCENT
    ai_filtered_result = extract_relevant_data(raw_html_text, query)

    app.status_label.configure(text="● Saving to database...", foreground="#7c5cff")
    db_success = save_log(url, query, ai_filtered_result)


    app.after(0, app.display_results, ai_filtered_result)

    if not db_success:

        print("Warning: Data extracted successfully, but could not connect to MySQL database.")


if __name__ == "__main__":

    app = ScraperApp(process_callback=handle_pipeline_execution)
    app.mainloop()