---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 571
---

# Histogram

A **histogram** is a graphical presentation of a frequency distribution used specifically for **continuous quantitative data**. It provides a visual summary of how data values are distributed across continuous intervals.

#### Key Characteristics and Construction
1. **The Axes:**
   * **X-axis (Abscissa):** Represents the variable character or class intervals (e.g., age groups, height, weight, blood pressure).
   * **Y-axis (Ordinate):** Represents the frequency (i.e., the number of observations or relative frequency) of these values.
2. **The Blocks (Rectangles):**
   * The data is represented as a series of adjacent blocks or rectangles.
   * Because the data is continuous, **there are no spaces between the blocks**. 
3. **Area Proportionality:**
   * The *area* of each rectangle is strictly proportional to the frequency. 
   * If the class intervals are equal and uniform, the height of the rectangle alone indicates the frequency. 
   * If the class intervals vary in size, the height must be adjusted (by dividing the frequency by the width of the interval) so that the *area* remains directly proportional to the frequency.

#### Applications and Importance
* **Epidemic Curves:** A histogram of cases plotted against time of onset forms an epidemic curve, helping to visualize whether an outbreak is a point-source or propagated epidemic.
* **Deriving Other Graphs:**
  * **Frequency Polygon:** Obtained by joining the mid-points of the tops of the histogram blocks.
  * **Frequency Curve:** When the sample size is extremely large and the class interval is reduced to a minimum, the jagged edges of a frequency polygon round off to form a smooth continuous frequency curve (e.g., the Normal or Gaussian Curve). 

> [!warning] Diagram Alert
> A histogram showing a frequency distribution of continuous data (e.g., diastolic blood pressure of adults), with continuous class intervals on the X-axis and frequency on the Y-axis. The rectangular blocks should touch each other without any gaps.

#### Histogram vs. Bar Chart
It is a common pitfall to confuse a histogram with a simple bar chart. Here is an exam-ready comparison:

| Feature | Histogram | Bar Chart |
| :--- | :--- | :--- |
| **Type of Data** | **Continuous** quantitative data (e.g., height, BP, age). | **Discrete** qualitative/categorical data (e.g., blood groups, sex). |
| **Spacing** | **No gaps** between the rectangles. | **Gaps/spaces** exist between the bars. |
| **Measurement** | The **area** of the block represents the frequency. | The **length/height** of the bar indicates the magnitude or frequency. |
| **Axis representation** | X-axis represents a continuous numerical scale. | X-axis represents distinct categories. |

#### Mnemonic to Remember Histogram Features
**H-I-S-T-O**
* **H**eight AND Area matter (Area = Frequency)
* **I**ntervals are plotted on the X-axis
* **S**paces are **ABSENT** (Continuous blocks)
* **T**racks Quantitative data 
* **O**bserve the shape to find the Normal Distribution

#### Clinical Relevance
In a clinical or community setting, a histogram is incredibly useful for instantly visualizing the health profile of a population. For instance, plotting the distribution of body mass index (BMI) or fasting blood sugar levels of a community on a histogram allows the medical officer to immediately see the skewness of the data—whether the majority of the population leans towards normal, overweight, or morbidly obese categories.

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
