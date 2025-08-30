# City Safety Analyzer (Simple)
Visualize monthly and yearly crime closure rates per city.

## Files
- dataset.csv — sample crime logs (City, Date, Status=Closed/Open)
- city_safety_analyzer.py — calculates closure rates and saves charts
- presentation.pptx — review presentation

## Run Locally
pip install pandas matplotlib
python city_safety_analyzer.py

## Run on Google Colab
!git clone https://github.com/yourusername/city-safety-analyzer.git
%cd city-safety-analyzer
!pip install pandas matplotlib
!python city_safety_analyzer.py

## Alert Rule
Flags <50% closure rate for quick attention.
