---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Cardiac Glycosides
up: 579
---

# Pathophysiology of Heart Failure

## Definition
**[[Heart failure]]** is a complex, progressive clinical syndrome in which the heart is unable to pump sufficient blood to meet the metabolic demands of the body tissues, or can do so only at an elevated filling pressure. 

## Types of Heart Failure
1. **Systolic heart failure (HFrEF - Heart failure with reduced ejection fraction)**: Characterized by an impaired ability of the heart to eject blood due to a loss of contractility. The ejection fraction is typically $\le$ 40%.
2. **Diastolic heart failure (HFpEF - Heart failure with preserved ejection fraction)**: Characterized by a defect in ventricular filling or cardiac relaxation. The myocardium becomes stiff, and despite a normal ejection fraction, the heart cannot fill adequately.

## Clinical Manifestations (Forward vs. Backward Failure)
The pathophysiology translates into two main symptom profiles:
* **Forward failure (Low output state):** Inadequate tissue perfusion leads to fatigue, dizziness, muscle weakness, and [[Common Respiratory symptoms#Dyspnea|dyspnea]] (shortness of breath), which are often aggravated by physical exercise.
* **Backward failure (Congestive state):** Increased ventricular filling pressure causes congestion of the organs upstream of the heart. This manifests clinically as peripheral edema, [[Hemodynamic Pulmonary Edema\|pulmonary edema]], [[ascites]], and [[Chronic Liver Disease|hepatomegaly]].

**Mnemonic to remember Heart failure symptoms: FACES**
* **F**atigue
* **A**ctivities limited
* **C**hest congestion (cough)
* **E**dema or ankle swelling
* **S**hortness of breath

## Four Interrelated Systems in the Pathophysiology
The underlying pathophysiology of heart failure is driven by a complex interplay of four major systems:

### 1. The Heart Itself (Cardiomyopathy of Overload)
* Any overload on the myocardiumâ€”such as a loss of functional muscle mass following a **[[Myocardial Infarction)|myocardial infarction]]**, pressure overload from **[[chronic hypertension]]**, or volume overload from **valvular defects**â€”eventually leads to the failure of the organ to produce sufficient [[cardiac output]].
* **Genetic defects** affecting cardiac myocytes and their organelles can lead to primary myocyte contractile dysfunction.
* **Cardiac remodeling:** Over time, the heart undergoes structural and morphological changes to adapt to the stress. This includes myocardial hypertrophy, chamber dilation, and interstitial fibrosis, which ultimately alter the heart's shape and further impair its pumping function.

### 2. Neurohumoral Regulatory Circuits
The initial drop in cardiac output triggers compensatory neurohumoral mechanisms. While these evolved as short-term physiological "fight-or-flight" responses to maintain [[blood pressure]] and preserve perfusion to vital organs (brain, heart), their chronic, sustained activation creates a deleterious vicious cycle.
* **Sympathetic Nervous System (SNS):** Increased sympathetic tone raises heart rate (chronotropy), increases myocardial contractility (inotropy), and causes systemic vasoconstriction. Chronically, this overstimulation increases the energy consumption and workload of the failing heart, causes beta-receptor downregulation, and promotes myocyte apoptosis and lethal [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]].
* **[[Renin-Angiotensin-Aldosterone System]] (RAAS):** Decreased renal perfusion stimulates renin release. [[Angiotensin|Angiotensin II]] acts as a potent vasoconstrictor (increasing afterload) and promotes pathological cardiac remodeling. It also stimulates the release of [[aldosterone]], leading to significant sodium and water retention.
* **Arginine Vasopressin (AVP) and Endothelin (ET):** Plasma levels of these potent vasoconstrictors increase significantly, further elevating the peripheral vascular resistance.
* **Natriuretic Peptides (ANP and BNP):** Secreted by the atria and ventricles in response to stretch and increased wall stress. They exert beneficial counter-regulatory effects (vasodilation, diuresis, natriuresis), but their effect is often overwhelmed by the dominant SNS and RAAS pathways.

### 3. The Vasculature
* **Endothelial dysfunction:** This is a hallmark of heart failure. It is characterized by an imbalance between vasodilating substances like **[[nitric oxide]] (NO)** and pro-constricting **[[reactive oxygen species]] (ROS)**.
* Increased ROS inactivates key vasodilatory enzymes like endothelial nitric oxide synthase (eNOS) and soluble guanylyl cyclase (sGC), favoring severe vasoconstriction and thereby increasing the afterload against which the failing heart must pump.

### 4. The Kidney
* The kidneys respond to the decreased renal blood flow and RAAS activation by massively retaining sodium and water.
* **Volume overload:** This fluid retention increases cardiac preload. While initially helping to boost stroke volume via the Frank-Starling mechanism, excessive volume soon causes severe ventricular dilation, elevating ventricular wall stress (a major determinant of myocardial oxygen demand), and leading to severe pulmonary congestion and systemic edema.

## Summary of Compensatory Mechanisms and Their Chronic Consequences
| Compensatory Mechanism | Short-term Benefit | Chronic Deleterious Effect |
| :--- | :--- | :--- |
| **Activation of Sympathetic Nervous System** | Maintains blood pressure & cardiac output | Increases cardiac workload, induces [[apoptosis]], causes receptor downregulation |
| **Activation of RAAS** | Maintains perfusion pressure | Severely increases afterload, promotes [[fibrosis]] and cardiac remodeling |
| **Sodium and Water Retention** | Increases preload to boost stroke volume | Causes pulmonary edema, peripheral edema, and excessive ventricular dilation |
| **Myocardial Hypertrophy** | Decreases ventricular wall stress | Increases myocardial oxygen demand, leads to myocardial ischemia and fibrosis |

> [!warning] Diagram Alert
> Flowchart depicting the vicious cycle of heart failure: Index event (e.g., MI) -> Decreased Cardiac Output -> Neurohumoral activation (SNS, RAAS, Vasopressin) -> Vasoconstriction & Fluid Retention -> Increased Afterload & Preload -> Increased Cardiac Workload and Wall Stress -> Further Cardiac Damage and Remodeling -> Further Decrease in Cardiac Output.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
