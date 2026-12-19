---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 227
---

# Laplace Law

### Definition and Formula

The Law of Laplace describes the mechanical relationship between transmural pressure, the radius of a cavity, wall thickness, and the resulting stress on the wall of a hollow spherical or cylindrical organ, such as the [[heart]] or the [[urinary bladder]]. 

In the context of cardiac physiology, it dictates the amount of myocardial wall stress the ventricular muscle must overcome to generate a specific intraventricular pressure during the cardiac cycle.

According to the modified Laplace Law for a thick-walled structure (like the ventricle):
**Stress = (P × R) / T**

*   **P** = Intraventricular Pressure 
*   **R** = Ventricular Radius (size of the cavity)
*   **T** = Wall Thickness of the ventricle

> [!warning] Diagram Alert
> schematic representation of the left ventricle showing pressure pushing outward, wall thickness, and cavity radius to illustrate the variables of laplace law

---

### Cardiac Adaptations Based on Laplace Law

The heart constantly remodels itself to maintain a normal, stable wall stress. Whenever either pressure or radius increases, the heart compensates by increasing its wall thickness to keep the overall stress balanced.

#### 1. Response to Volume Overload (Increased Radius)
When there is an increased [[venous return]] or valve regurgitation, the heart experiences volume overload.
*   **Phase of Dilation:** In the early phase, the ventricle dilates to accommodate the extra blood volume. This increases the ventricular radius (R). 
*   **Mechanical Consequence:** According to the Law of Laplace, an increased radius directly causes an increase in wall stress.
*   **Compensation:** The heart undergoes eccentric hypertrophy (adding sarcomeres in series). This causes a moderate increase in wall thickness (T) which normalizes the wall stress by proportionately matching the increased radius.

#### 2. Response to Pressure Overload (Increased Pressure)
In conditions like [[systemic hypertension]] or [[aortic stenosis]], the heart must pump against high resistance, experiencing pressure overload.
*   **Mechanical Consequence:** The higher intraventricular pressure (P) required to eject blood drastically increases wall stress.
*   **Compensation:** The heart undergoes concentric hypertrophy (adding sarcomeres in parallel). This significantly increases wall thickness (T) without dilating the chamber, thereby bringing the elevated wall stress back down to a normal baseline.

### Comparison of Cardiac Hypertrophy Types

| Feature | Eccentric Hypertrophy | Concentric Hypertrophy |
| :--- | :--- | :--- |
| **Primary Trigger** | Volume overload | Pressure overload |
| **Pathological Cause** | Valve regurgitation, increased [[Normal maintenance fluid and electrolyte requirements\|extracellular fluid volume]] | [[Cardiovascular Diseases\|Hypertension]], aortic stenosis |
| **Chamber Size (Radius)** | Markedly Increased | Normal or Decreased |
| **Wall Thickness** | Moderately Increased | Markedly Increased |
| **Goal via Laplace Law** | Counteract increased Radius (R) | Counteract increased Pressure (P) |

---

### Pathophysiological Implications: Heart Failure

The Law of Laplace perfectly explains the mechanical deterioration seen in a failing, dilated heart. 

*   **The Stage of Failure:** If the dilation of the heart progresses beyond the compensatory ability of eccentric hypertrophy, the ventricular cavity size increases tremendously. 
*   **Vicious Cycle:** Because the ventricular radius (R) is vastly enlarged but the wall thickness (T) cannot keep up, the wall stress skyrockets. 
*   **Myocardial Oxygen Demand:** The greatly increased wall stress means the myocardial cells must expend exponentially more energy and require much higher myocardial oxygen consumption to generate the same pumping force. 
*   **Result:** This immense, uncompensated wall stress physically heralds [[heart failure]]. The dilated heart fails faster because it cannot overcome the mechanical disadvantage dictated by the Laplace Law.

---

### Application in Other Hollow Organs
While paramount in cardiac physiology, the Law of Laplace also governs other organs:
*   **Urinary Bladder:** The pressure within a spherical viscus like the bladder equals twice the wall tension divided by the radius. As the bladder fills with urine, both the wall tension and the radius increase simultaneously. Due to this proportional increase, the actual intravesical pressure rises only slightly until the organ reaches its relatively full capacity.

---

**Mnemonic:**
To remember the variables of the Laplace equation for Wall Stress:
**"PRoTect the Heart"**
**P**ressure × **R**adius / **T**hickness = Stress. (The heart must *protect* itself by increasing *Thickness* whenever *Pressure* or *Radius* goes up!).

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
