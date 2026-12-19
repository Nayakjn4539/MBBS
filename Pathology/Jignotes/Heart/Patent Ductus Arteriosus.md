---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 397
---

# Patent Ductus Arteriosus

### **Patent Ductus Arteriosus (PDA)**

**Definition**
Patent Ductus Arteriosus (PDA) is an acyanotic [[Congenital Heart Disease]] characterized by the persistence of the Ductus Arteriosus, a normal fetal vascular channel that connects the Pulmonary Artery to the Descending Aorta. 

**Fetal vs. Postnatal Physiology**
*   **Fetal Life:** The Ductus Arteriosus allows right ventricular blood to bypass the unexpanded, fluid-filled fetal lungs, shunting blood directly from the Pulmonary Artery to the Aorta.
*   **Normal Postnatal Closure:**
    1.  *Functional closure:* Occurs within 1 to 2 days after birth due to increased arterial oxygenation and a sharp decline in local Prostaglandin E2 (PGE2) levels.
    2.  *Anatomical closure:* Occurs within 2 to 8 weeks of life, resulting in progressive fibrosis and formation of the Ligamentum Arteriosum.

> [!warning] Diagram Alert
> flowchart showing the sequence of normal ductus arteriosus closure versus the failure of closure leading to patent ductus arteriosus and left-to-right shunting

**Etiology and Risk Factors**
Most cases of PDA are sporadic, but several predisposing factors increase the risk of delayed or failed closure:
*   **Prematurity:** Immaturity of the ductal smooth muscle and an altered contractile response to oxygen.
*   **[[Congenital Rubella Syndrome]]:** Maternal rubella infection during the first trimester is a classic and prominent infectious association.
*   **Hypoxia:** Births at high altitude or conditions causing neonatal respiratory distress.
*   **Genetic Factors:** It can be associated with chromosomal anomalies or inherited as an isolated defect.

**Pathophysiology and Haemodynamics**
Because systemic aortic pressure is significantly higher than pulmonary arterial pressure throughout the entire cardiac cycle, blood continuously flows backward from the Aorta into the Pulmonary Artery.
*   **Left-to-Right Shunt:** Excess blood volume overloads the pulmonary circulation.
*   **Increased Venous Return:** The excess pulmonary blood flow returns directly to the Left Atrium and Left Ventricle, causing volume overload, left-sided cardiac chamber dilatation, and Left Ventricular Hypertrophy.
*   **[[Pulmonary Hypertension]]:** Chronic exposure of the pulmonary vasculature to high pressure and high volume leads to reactive vasoconstriction and eventually permanent medial hypertrophy and intimal fibrosis of the pulmonary arterioles.
*   **[[Heart Disease in Pregnancy#Eisenmenger Syndrome|Eisenmenger Syndrome]]:** If pulmonary vascular resistance eventually exceeds systemic vascular resistance, the shunt reverses to a *Right-to-Left Shunt*, leading to unoxygenated blood entering the systemic circulation. Because the PDA connects to the aorta distal to the left subclavian artery, this results in **Differential Cyanosis** (cyanosis and clubbing isolated to the lower extremities).

**Clinical Features**
The clinical presentation is heavily dependent on the size of the ductus and the volume of the shunt.
*   *Small PDA:* Often asymptomatic and discovered incidentally during physical examination.
*   *Moderate to Large PDA:*
    *   **Machinery Murmur:** A harsh, continuous "machinery-like" murmur heard best at the left upper sternal border.
    *   **Widened Pulse Pressure:** Due to aortic run-off into the pulmonary circulation during diastole, presenting with bounding or "water-hammer" pulses.
    *   Features of **Congestive Heart Failure**: Tachycardia, tachypnea, poor feeding, and poor weight gain in infants.

**Morphological Features**

| Feature | Description |
| :--- | :--- |
| **Gross Appearance** | A distinct vessel bridging the origin of the left Pulmonary Artery to the Descending Aorta just distal to the origin of the left subclavian artery. |
| **Cardiac Changes** | Dilation and hypertrophy of the Left Atrium and Left Ventricle. The Right Ventricle may also hypertrophy if Pulmonary Hypertension develops. |
| **Pulmonary Vasculature** | Features of Pulmonary Arteriosclerosis in long-standing cases due to chronic high-pressure flow. |

**Complications**
*   **Congestive Heart Failure** (Primarily Left-sided).
*   **Infective Endarteritis:** Vegetations can form at the site of the PDA due to high-pressure jet lesions damaging the endothelial lining.
*   **Eisenmenger Syndrome:** Irreversible pulmonary vascular disease with shunt reversal.
*   **Aneurysmal dilatation** and potential rupture of the ductus.

**Mnemonic for PDA Pharmacology**
To remember the pharmacological management of the Ductus Arteriosus:
*   **P**rostaglandins **P**rolong (Keep it open—vital for survival if the patient has a ductal-dependent lesion like Transposition of the Great Arteries).
*   **I**ndomethacin **I**nhibits (Closes the PDA by inhibiting prostaglandin synthesis).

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
