---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 580
---

# Illustrate with examples the best graph to depict

### **<u>Scatter Diagram (Correlation Diagram)</u>**

The best graph to depict the relationship (correlation) between two quantitative (continuous) variables is the **Scatter Diagram**, also known as a **Dot Diagram** or **XY Diagram**. 

A scatter diagram visually presents the extent and nature of the correlation between two variables measured in the same person or group.

#### **Key Features of a Scatter Diagram**
1. **Axes Placement:** 
   * **X-axis (Horizontal):** Represents the *independent* variable (e.g., age, height).
   * **Y-axis (Vertical):** Represents the *dependent* or *outcome* variable (e.g., blood pressure, weight).
2. **Plotting:** Each pair of observations (X, Y) is plotted as a single dot. The varying frequencies of the characters give a number of intersecting points that show a "scatter".
3. **Trend Line:** An imaginary line (line of best fit or regression line) is often drawn through the cluster of dots to show the direction and strength of the correlation at a glance.

> [!warning] Diagram Alert
> A scatter diagram showing dots clustered around a straight line moving upwards from left to right, indicating a positive correlation between height on the X-axis and weight on the Y-axis

#### **Types of Relationships Depicted**
The pattern of scattered dots reveals the nature of the correlation, measured by the **Correlation Coefficient (*r*)**, which ranges from –1 to +1.

| **Type of Correlation** | **Value of '*r*'** | **Appearance on Scatter Diagram** | **Examples** |
| :--- | :--- | :--- | :--- |
| **Perfectly Positive** | *r* = +1 | All dots fall exactly on a straight line rising from bottom-left to top-right. | Theoretical (rare in biology); e.g., Volume of a gas increasing perfectly with temperature. |
| **Moderately Positive** | 0 < *r* < +1 | Dots cluster around an upward-sloping imaginary line. Rise in one variable leads to a rise in another. | Height and Weight; Fat intake and Sugar intake. |
| **Perfectly Negative** | *r* = -1 | All dots fall exactly on a straight line falling from top-left to bottom-right. | Theoretical; e.g., Pressure and volume of a gas at a constant temperature. |
| **Moderately Negative** | -1 < *r* < 0 | Dots cluster around a downward-sloping imaginary line. Rise in one variable leads to a fall in another. | Age and Vital capacity in adults; Income and Infant Mortality Rate. |
| **No Correlation** | *r* = 0 | Dots are widely scattered with no discernible pattern or trend line. Variables are completely independent. | Height and Pulse rate. |

#### **Mnemonic to Remember Scatter Diagrams**
To remember the core concepts of this graph, remember that dots just **S.C.A.T.T.E.R.** everywhere!
* **S** - **S**hows relationship between variables.
* **C** - **C**ontinuous (quantitative) data only.
* **A** - **A**xes matter (Y = Dependent, X = Independent).
* **T** - **T**rend line (regression line) reveals the direction.
* **T** - **T**wo variables measured in the same individual.
* **E** - **E**xtent of correlation is measured by '*r*'.
* **R** - **R**eveals Positive (+), Negative (–), or Zero (0) correlation.

#### **Clinical Relevance**
In epidemiological and clinical research, scatter diagrams are highly utilized to identify and quantify risk factors for non-communicable diseases. For example, a community medicine expert might plot a patient's **Body Mass Index (BMI)** on the X-axis against their **Systolic Blood Pressure** on the Y-axis. A positive scatter trend immediately alerts the physician that as obesity increases in the community, the risk of hypertension rises proportionally, guiding targeted lifestyle interventions.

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
