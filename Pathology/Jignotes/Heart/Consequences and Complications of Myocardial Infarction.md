---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 408
---

# Consequences and Complications of Myocardial Infarction

An [[Myocardial Infarction)|Acute Myocardial Infarction]] (MI) is a catastrophic event in which myocardial ischaemia induces cellular necrosis. Most deaths occur within the first hour of onset, and approximately three-fourths of surviving patients develop one or more complications. The risk of complications depends primarily on the infarct size, the specific location, and the fraction of the Ventricular wall thickness involved.

> [!warning] Diagram Alert
> Flowchart illustrating the evolution of myocardial infarction leading to progressive heart failure, arrhythmias, and other structural complications

#### Classification of Complications
Complications are broadly classified based on their timeline of manifestation into early (acute) and late complications.

| **Timing** | **Complications** |
| :--- | :--- |
| **Early Complications (< 72 hours)** | [[Cardiogenic shock]], [[Common pre-operarive problems and management#Arrhythmias\|Arrhythmias]], Acute pulmonary oedema, Cardiac tamponade (from rupture), Acute fibrinous pericarditis. |
| **Late Complications (> 72 hours to weeks/months)** | Cardiac aneurysm, Chronic ischaemic heart disease (Ischaemic cardiomyopathy), Congestive heart failure, Mural thrombus, Dressler syndrome. |

**Mnemonic to remember MI complications: CRAMPED**
*   **C** - Cardiogenic Shock / Contractile Dysfunction
*   **R** - Rupture (Ventricular, Septal, Papillary)
*   **A** - Arrhythmias
*   **M** - Mural Thrombus
*   **P** - [[Pericarditis]]
*   **E** - Extension of Infarct / Expansion
*   **D** - Dressler Syndrome 

---

#### 1. Left Ventricular Contractile Dysfunction and Cardiogenic Shock
The degree of abnormality in Left ventricular function is directly proportional to the size of the infarcted area. 
*   **Left Ventricular Failure:** This manifests with hypotension and Pulmonary vascular congestion (causing Acute pulmonary oedema).
*   **Cardiogenic Shock (Pump Failure):** This is a severe form of contractile dysfunction seen in 10-15% of cases. It typically occurs when a large infarct involves more than 40% of the Left ventricle area and is associated with a remarkably high mortality rate of 70%.

#### 2. Arrhythmias
Arrhythmias are a frequent consequence of Myocardial irritability and conduction disturbances caused by ischaemic injury. They are the most common cause of [[Sudden cardiac death]] following an MI.
*   Presentations include [[Abnormal Sinus Rhythms#Sinus Tachycardia|Sinus tachycardia]], [[Bradycardia]], Ventricular premature contractions, Ventricular tachycardia, Ventricular fibrillation, and Asystole.
*   Infarcts involving the inferoseptal region (which houses the Bundle of His) are strongly associated with heart block.

#### 3. Myocardial Rupture
Necrotic Myocardium is structurally weak, making it prone to mechanical tearing, typically between 3 to 7 days post-infarction when the necrosis is softened by macrophage infiltration. Transmural necrosis is the primary prerequisite for rupture.
*   **Ventricular Free Wall Rupture:** The most common form of rupture, leading to massive Haemopericardium and rapidly fatal Cardiac tamponade.
*   **Interventricular Septum Rupture:** Results in an acute, acquired [[Ventricular septal defect]] (VSD), causing a left-to-right shunt.
*   **Papillary Muscle Rupture:** Leads to acute, severe Mitral regurgitation.

#### 4. Pericarditis
*   **Acute Fibrinous Pericarditis:** A sterile Pericarditis that frequently appears around the second day following a transmural infarct. It represents a localized inflammatory reaction to the underlying necrotic muscle. It is often of no major functional significance and resolves spontaneously.
*   **Dressler Syndrome:** Also known as Postmyocardial infarction syndrome, it is an autoimmune reaction against necrotic muscle antigens. It typically occurs weeks to months (1 to 6 weeks) after the infarction. Patients present with fever, Pericarditis, and Pleurisy (or pneumonitis). It is treated effectively with aspirin, NSAIDs, or corticosteroids.

#### 5. Mural Thrombus and Thromboembolism
A combination of factors provides an ideal environment for the formation of a Mural thrombus within the cardiac chambers:
*   Attenuated myocardial contractility leading to blood stasis.
*   Chamber dilation.
*   Endocardial damage over the infarcted area creating a highly thrombogenic surface.
*   These thrombi pose a significant risk for systemic embolization, leading to infarcts in the brain, kidneys, spleen, or intestine.

#### 6. Ventricular Aneurysm
A late complication where the healed fibrous scar tissue weakens and stretches under intraventricular pressure, resulting in an outward bulging of the ventricular wall. 
*   They most commonly occur following large anteroapical infarcts.
*   While these aneurysms rarely rupture due to their dense, tough collagenous wall, they greatly increase the risk for Mural thrombus formation, arrhythmias, and heart failure.

#### 7. Infarct Extension and Expansion
*   **Infarct Expansion:** Refers to the disproportionate stretching, thinning, and dilation of the necrotic zone (especially in anteroseptal infarcts) due to the mechanical weakening of the dying muscle.
*   **Infarct Extension:** Refers to new necrosis developing adjacent to the original infarct.

#### 8. Papillary Muscle Dysfunction
Even without frank rupture, ischaemic injury to the Papillary muscle and its underlying myocardium can result in significant postinfarct Mitral regurgitation. Over time, this may evolve into papillary muscle fibrosis.

#### 9. Progressive Late Heart Failure
This condition is designated as Chronic ischaemic heart disease (or Ischaemic cardiomyopathy). It represents progressive Congestive heart failure that develops as a consequence of accumulated ischaemic myocardial damage and the eventual functional decompensation of the hypertrophied, non-infarcted Myocardium.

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
