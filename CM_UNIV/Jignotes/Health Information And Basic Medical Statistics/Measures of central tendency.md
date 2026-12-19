---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 560
---

### **Measures of Central Tendency**

Measures of central tendency (or statistical averages) are summary indices that describe the central point or the "most characteristic value" of a set of measurements. In any large series, nearly 50% of observations lie above and 50% lie below this central value. It provides a mental picture of the central value around which other observations are dispersed, allowing for easy comparison between different groups.

The three most common types of averages used in medical statistics are the **Mean**, **Median**, and **Mode**.

---

### **1. The Arithmetic Mean (Average)**
The arithmetic mean is the most widely used measure of central position. 

*   **Definition:** It is the expected value obtained by summing all individual observations in a series and dividing the total by the number of observations.
*   **Formula:** $\bar{X} = \frac{\sum X}{n}$ (where $\sum X$ is the sum of all observations and $n$ is the total number of observations).
*   **Advantages:**
    *   It is easy to calculate and understand.
    *   It is the *best* and most mathematically sound measure because it utilizes **all** the observations in the data.
    *   It is the foundational parameter used in further tests of significance (e.g., standard deviation, standard error, Z-test, t-test).
*   **Disadvantages:**
    *   It is highly sensitive to and unduly influenced by **extreme or abnormal values (outliers)**. 
    *   It can sometimes yield ridiculous fractions (e.g., stating the average number of children born to a woman is 4.76).

### **2. The Median**
The median is a measure of position that does not depend upon the exact total sum of the items.

*   **Definition:** It is the middlemost observation when the data is arranged in either an ascending or descending order of magnitude. It represents the 50th percentile (or 2nd Quartile, $Q_2$) of a distribution.
*   **Calculation:**
    *   *For an odd number of observations:* It is the exact middle value. Formula: $\frac{n+1}{2}$th value.
    *   *For an even number of observations:* It is the average of the two middle values. 
*   **Advantages:**
    *   It is completely **unaffected by extreme values (outliers)**.
    *   When extreme values are present, the median is much nearer to the truth and more representative of the data than the mean.

### **3. The Mode**
The mode is the most frequently occurring observation in a series. 

*   **Definition:** It is the most "fashionable" value or the item that repeats the maximum number of times in a dataset.
*   **Advantages:** It is easy to understand and is not distorted by extreme items.
*   **Disadvantages:** Its exact location is often uncertain and not clearly defined. A dataset can also have multiple modes (bimodal/multimodal) or no mode at all. Therefore, it is rarely used in biological or medical statistics.

---

### **Comparison Table: Mean vs. Median vs. Mode**

| Feature | Mean | Median | Mode |
| :--- | :--- | :--- | :--- |
| **Concept** | The mathematical average. | The middle-most value. | The most frequent value. |
| **Effect of Outliers** | Highly affected by extreme values. | Unaffected by extreme values. | Unaffected by extreme values. |
| **Requirement** | Needs exact measurement of all data. | Data must be ordered (ascending/descending). | Identifies repetition. |
| **Usage in Medicine** | Most commonly used (basis for standard deviation & significance tests). | Used for skewed data (e.g., hospital stay durations). | Rarely used. |

---

### **Clinical Relevance & Application**
*   **Hospital Stay Durations:** If you are studying the *duration of stay in a hospital ward*, the Median is a far better indicator than the Mean. A few patients having an unusually long stay (e.g., 73 days) will heavily distort the Mean, whereas the Median will accurately reflect the typical patient's stay.
*   **Biomarkers & Laboratory Values:** For continuous biological data like blood pressure or height, the Mean is preferred as it follows a normal distribution and allows clinicians to determine normal physiological limits (e.g., Mean $\pm$ 2 Standard Deviations).
*   **Highly Skewed Data:** For biological variables with heavy rightward skew (like C-reactive protein levels), the *Geometric Mean* (arithmetic mean of log-transformed data) or the *Median* provides a much more accurate clinical picture of typical values.

---

### **Relationship in Different Distributions (Skewness)**

The relationship between these three measures helps identify the shape of a population's data distribution:

1.  **Normal (Gaussian) Distribution:** Perfectly symmetrical bell shape.
    *   **Mean = Median = Mode** (they all coincide at the center).
2.  **Right (Positive) Skew:** The tail of the graph extends to the right (pulled by extremely high values).
    *   **Mean > Median > Mode**.
3.  **Left (Negative) Skew:** The tail of the graph extends to the left (pulled by extremely low values).
    *   **Mean < Median < Mode**.

> [!warning] Diagram Alert
> Three side-by-side graphs showing a symmetrical Normal Curve (Mean=Median=Mode), a Right Skewed Curve (Mean pulled right), and a Left Skewed Curve (Mean pulled left)

---

### **Mnemonic to Remember**
To never confuse the three M's of central tendency:
*   **M**ean requires **M**aths (Calculate the total average).
*   **M**edian stands in the **M**iddle (Like the median strip on a highway, but you must line the cars up first!).
*   **M**ode is the **M**ost popular / **M**ost fashionable (The one that shows up the most).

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
