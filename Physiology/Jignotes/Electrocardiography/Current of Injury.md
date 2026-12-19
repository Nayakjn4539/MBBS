---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 263
---

# Current of Injury

### **Definition and Pathogenesis**
* The **current of injury** (or injury potential) refers to the continuous flow of electrical current between a region of damaged [[cardiac muscle]] and the surrounding normal, healthy myocardium.
* When the heart muscle undergoes damage—most commonly due to **myocardial ischemia** or **[[Myocardial Infarction)|myocardial infarction]]**—the affected tissue fails to repolarize completely. 
* As a result, the injured area remains permanently or partially depolarized, maintaining a negative charge on its outer surface relative to the positively charged exterior of the normal, resting cardiac muscle cells. 

### **Mechanism of Current Flow**
* In a normal resting heart, the entire outer surface of the myocardium is positively charged, and no current flows.
* In the presence of tissue damage, the difference in electrical potential between the pathologically depolarized (electronegative) injured area and the normally polarized (electropositive) healthy area creates a constant electrical circuit.
* This current flows continuously, even during diastole, directly altering the baseline properties of the electrocardiogram (ECG).

### **Vectorial Analysis of the Injury Potential**
* The **cardiac vector** representing the injury potential can be mapped on the ECG to pinpoint the exact anatomical location of the myocardial damage.
* **Negative End:** The tail (negative end) of the vector points directly toward the permanently depolarized, "injured" area of the ventricles.
* **Positive End:** The head (positive end) of the vector points away from the injury, toward the healthy, normally polarized myocardial tissue.
* *Example:* If an injury potential vector points from right to left and slightly upward (an axis of about −30 degrees), the negative end identifies the injured area, which in this case would be located in the lateral wall of the right ventricle.

> [!warning] Diagram Alert
> Illustration of a partially depolarized heart showing the flow of electrical current between the injured and normal myocardium including the resultant cardiac vector pointing away from the injured area

### **ECG Manifestations: ST and TQ Segment Changes**
The current of injury profoundly affects the electrocardiogram, primarily causing shifts in the **[[ST segment]]** and **TQ segment**. There are three major cellular abnormalities of membrane polarization in an infarcted area that contribute to these classic ECG findings:

| Defect in Infarcted Cells | Direction of Current Flow | Resultant ECG Change (in Leads over Infarct) |
| :--- | :--- | :--- |
| **Rapid repolarization** | Out of the infarct | **ST segment elevation** |
| **Decreased resting membrane potential** | Into the infarct | **TQ segment depression** (which manifests and is read as apparent **ST segment elevation**) |
| **Delayed depolarization** | Out of the infarct | **ST segment elevation** |

* **The TQ Segment Shift:** The ECG machine establishes its isoelectric baseline during the TQ interval (diastole). If a current of injury depresses the TQ segment, the machine's baseline is artificially lowered. Consequently, when the entire heart depolarizes during systole (momentarily eliminating the potential difference between healthy and injured tissue), the ST segment returns to true zero, which now appears falsely elevated relative to the lowered baseline.

### **Clinical Correlates**

#### **1. Acute Myocardial Infarction (AMI)**
* Severe and prolonged interruption of blood supply causes irreversible cell death.
* This produces a strong, persistent current of injury that manifests as prominent **ST segment elevation** in the ECG leads directly overlying the area of infarction.
* Leads located on the opposite side of the heart will record reciprocal **ST segment depression**.

#### **2. [[Angina Pectoris]]**
* A clinical syndrome defined by chest pain (often radiating to the left neck and down the left arm) due to moderate **myocardial ischemia**.
* Typically, no pain or current of injury is present while the patient is at rest.
* When the [[heart]] is overworked (e.g., during physical exertion or severe emotional strain), the relative lack of oxygen induces transient ischemic changes.
* A temporary current of injury appears, producing ST segment deviations that resolve once the [[Acute Limb ischemia|ischemia]] is alleviated by rest or appropriate medication.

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
