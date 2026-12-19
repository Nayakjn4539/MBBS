---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 561
---

### Presentation of Statistical Data

Statistical data, once collected, must be arranged purposively to bring out the important points clearly and strikingly. An intelligent presentation makes the data more comprehensible and aids the reader in the quick understanding of complicated data. 

There are two main methods of presenting frequencies of a variable: **Tabulation** and **Drawing (Charts and Diagrams)**.

---

### A. Tabulation
Tabulation is the first step before the data is used for analysis or interpretation. It is a device for presenting a mass of statistical data in a concise and simple format. 

#### <u>General Principles of Designing Tables</u>
To ensure tables are scientifically accurate and easy to read, certain general principles must be followed:
*   **Numbering:** Tables should be numbered (e.g., Table 1, Table 2).
*   **Title:** A brief and self-explanatory title must be given to each table.
*   **Headings:** The headings of columns or rows should be clear and concise.
*   **Order of Data:** Data must be presented chronologically, alphabetically, geographically, or according to size/importance.
*   **Comparison:** If percentages or averages are to be compared, they should be placed as close together as possible.
*   **Arrangement:** A vertical arrangement is better than a horizontal one because it is easier to scan data from top to bottom.
*   **Size:** No table should be too large or overly complex.
*   **Footnotes:** Explanatory notes or additional information should be provided as footnotes where necessary.

#### <u>Types of Tables</u>
1.  **Master Table:** All initial readings are serially recorded as per the designed proforma. It is essential when the number of observations is large and several attributes have to be studied (e.g., thesis data).
2.  **Simple Table:** The characteristic under observation is fixed, and the number or frequency of events is small. 
3.  **Frequency Distribution Table:** This groups a large number of series or observations into a small manageable number of groups. It records how frequently a characteristic or event occurs. 

---

### B. Charts and Diagrams (Drawing)
Charts and diagrams have a powerful impact on the imagination of people and are popular media for expressing statistical data. 

> **Mnemonic to remember which graph belongs to which data type!**
> 
> *For Qualitative (Discrete) Data:* **B-P-P-M** (Like measuring **B**lood **P**ressure **P**er **M**inute)
> *   **B**ar Diagram
> *   **P**ie Chart
> *   **P**ictogram
> *   **M**ap Diagram / Spot Map
> 
> *For Quantitative (Continuous) Data:* **H-F-L-O-S** (Think: **H**ealthy **F**ellows **L**ove **O**utdoor **S**ports)
> *   **H**istogram
> *   **F**requency Polygon / Curve
> *   **L**ine Chart
> *   **O**give (Cumulative Frequency)
> *   **S**catter Diagram

#### <u>1. Presentation of Qualitative (Discrete) Data</u>

*   **Bar Chart/Diagram:** This is the most versatile of all statistical diagrams and is used for the visual comparison of the magnitude of different frequencies in discrete data. The length of the bar is proportional to the magnitude to be represented. The space between any two bars should be adjusted neatly, usually kept at half the width of the bar. 
    *   *Types:* Simple bar diagram, Multiple bar diagram, Component/Proportional bar diagram.
*   **Pie Chart (Sector Diagram):** The frequency of each group is shown in a circle, depicted by the degree of the angle. The area of each segment depends upon the angle, and all categories are mutually exclusive, adding up to 100% (360 degrees). 
*   **Pictogram (Picture Diagram):** Small pictures or symbols are used to present the data. It is a highly popular method of presenting data to the lay public or those who cannot understand orthodox charts.
*   **Map Diagram / Spot Map:** Prepared to show the geographical distribution of frequencies of a characteristic (e.g., diseases). Each spot or dot marks one frequency, helping to pinpoint clusters or local variations.
    *   *> [!warning] Diagram Alert
> John Snow's Spot Map of London showing clustering of cholera cases around the Broad Street water pump.*

#### <u>2. Presentation of Quantitative (Continuous) Data</u>

*   **Histogram:** A graphical presentation of a frequency distribution. Class intervals are marked on the horizontal line (x-axis), and frequency is marked on the vertical line (y-axis). The area of the rectangles varies with the frequency, and there are no spaces between the blocks.
*   **Frequency Polygon:** An area diagram of frequency distribution developed over a histogram. It is obtained by joining the mid-points of the histogram blocks at the heights of their frequencies using straight lines.
*   **Frequency Curve:** When the number of observations is very large and the group interval is reduced, the frequency polygon loses its angulations and becomes a smooth curve. 
*   **Line Chart / Graph:** This shows the trend of an event occurring over a period of time, indicating a rise, fall, or fluctuations. 
*   **Cumulative Frequency Diagram (Ogive):** A graph of the cumulative relative frequency distribution. It is an uprising curve used to locate percentiles and the median (which is the 50th percentile). 
*   **Scatter / Dot Diagram:** Used to depict the correlation (relationship) between two quantitative variables in the same individual. A line is drawn through the scatter of dots to show the nature and extent of the correlation at a glance. 

---

### Summary Table for Statistical Representation

| Variable Type | Data Nature | Examples of Variables | Preferred Statistical Graphs |
| :--- | :--- | :--- | :--- |
| **Qualitative** | Discrete (Categorical) | Blood groups, Gender, Religion, Types of disease | Bar charts, Pie charts, Pictograms, Spot maps |
| **Quantitative** | Continuous (Metric) | Height, Weight, Blood pressure, Hemoglobin level, Pulse rate | Histograms, Frequency polygons, Frequency curves, Line charts, Scatter plots, Ogives |

---

### 💡 Clinical Relevance
Proper presentation of statistical data is the backbone of epidemiological surveillance and public health administration. A spot map quickly identifies the epicenter of a localized infectious outbreak (like Cholera or Dengue) enabling targeted environmental control. Line charts of disease incidence allow public health experts to spot periodic, seasonal, or secular trends, which are vital for predicting future epidemics (like Influenza pandemics) and allocating resources appropriately. Histograms and frequency curves define the "normalcy" boundaries of physiological data (like blood pressure or birth weights), immediately highlighting pathological deviations in clinical practice.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
