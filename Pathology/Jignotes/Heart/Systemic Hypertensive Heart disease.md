---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 412
---

### Systemic Hypertensive Heart Disease

Systemic Hypertensive Heart disease (HHD) is a direct consequence of the increased demands placed on the heart by [[systemic hypertension]], causing pressure overload and subsequent ventricular hypertrophy. 

#### Diagnostic Criteria
The minimal pathologic criteria for the diagnosis of Systemic Hypertensive Heart disease include:
1. Presence of left ventricular hypertrophy (usually concentric) in the absence of other cardiovascular pathology.
2. Clinical history or pathologic evidence of hypertension in other organs (e.g., [[kidney]]).

#### Pathogenesis and Pathophysiology
The development of Systemic Hypertensive Heart disease is an initially adaptive mechanism that ultimately becomes maladaptive and destructive.

1. **Increased Resistance:** Chronic hypertension leads to increased peripheral vascular resistance.
2. **Pressure Overload:** This resistance creates increased impedance to ventricular emptying, resulting in pressure overload in the left ventricle.
3. **Compensatory Hypertrophy:** To overcome the pressure and maintain [[cardiac output]], the myocardium undergoes a compensatory response known as left ventricular hypertrophy.
4. **Decompensation:** Eventually, the hypertrophy exceeds the compensatory capacity of the left ventricle. The hypertrophied muscle demands more oxygen, while compliance decreases.
5. **Failure:** This leads to myocardial dysfunction, myocardial "demand" ischemia, cardiac dilation (eccentric hypertrophy), and [[Heart failure|congestive heart failure]].

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of hypertensive heart disease from increased peripheral vascular resistance to pressure overload, concentric left ventricular hypertrophy, and eventual left ventricular dilatation and failure

#### Morphologic Features

| Feature Type | Pathologic Description |
| :--- | :--- |
| **Gross Pathology** | • The heart is heavy, often weighing over 500 gm.<br>• **Concentric hypertrophy**: Marked concentric thickening of the left ventricular wall, causing a significant reduction in lumen size.<br>• **Eccentric hypertrophy**: If the heart decompensates and fails, the lumen becomes dilated, and the wall thickness may appear deceptively normal despite increased mass.<br>• **Left atrial enlargement**: Secondary to left ventricular diastolic dysfunction (stiff ventricle). |
| **Microscopic Pathology** | • *Early change:* Increase in the transverse diameter of individual cardiac myocytes.<br>• *Advanced stage:* Marked cellular and nuclear enlargement (pleomorphism) of myocardial fibers.<br>• Degeneration of myocardial fibers with focal necrosis.<br>• Accumulation of perivascular fibrosis and interstitial fibrosis due to relative hypoxia of the overgrown muscle fibers. |

> [!warning] Diagram Alert
> microscopic view showing hypertrophied cardiac myocytes with enlarged, hyperchromatic boxcar nuclei surrounded by extensive interstitial fibrosis

#### Clinical Features and Complications
Compensated Systemic Hypertensive Heart disease may be completely asymptomatic, presenting only with electrocardiogram or echocardiogram evidence of left ventricular enlargement. As the disease progresses, it comes to clinical attention via severe complications. 

Depending on the severity, duration, underlying basis of the hypertension, and the adequacy of therapeutic control, the patient may suffer from:
*   **[[Atrial fibrillation]]**: Induced by the stretching of the conduction system from left atrial enlargement.
*   **[[Ischemic heart disease]]**: Hypertension potentiates coronary atherosclerosis. Additionally, the massively hypertrophied muscle increases oxygen demand, leading to demand ischemia even without significant coronary artery stenosis.
*   **Congestive heart failure**: Progressive deterioration of the pump function.
*   **[[Sudden cardiac death]]**: Often triggered by fatal [[cardiac arrhythmias]].

*Note: Effective medical control of hypertension can not only prevent further [[cardiac hypertrophy]] but can also induce its regression.*

#### Mnemonic
To remember the major complications and clinical outcomes of **Systemic Hypertensive Heart Disease**, use the mnemonic **FAILS**:
*   **F** – **Fibrillation** (Atrial fibrillation due to left atrial enlargement)
*   **A** – **[[Atherosclerosis]]** acceleration (Promotes coronary artery disease)
*   **I** – **Ischemia** (Demand ischemia from hypertrophic myocytes)
*   **L** – **Left heart failure** (Progressive decompensation)
*   **S** – **Sudden cardiac death** (Due to fatal arrhythmias)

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
