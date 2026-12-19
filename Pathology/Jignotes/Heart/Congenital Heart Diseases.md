---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 393
---

# Congenital Heart Diseases

### Definition and Overview

[[Congenital Heart Disease]] (CHD) represents a diverse group of abnormalities of the heart and [[blood vessels]] that are present since birth. These structural defects arise due to faulty [[Hyaluronic acid|embryogenesis]] occurring predominantly during the third to eighth gestational weeks, the critical period when major cardiovascular structures develop. 

> [!warning] Diagram Alert
> timeline showing normal embryogenesis of the heart from the third to eighth gestational weeks and highlighting potential developmental points of failure

### Aetiopathogenesis

The pathogenesis of Congenital Heart Disease is multifactorial, involving a combination of genetic predispositions and environmental exposures (maternal risks) that act as teratogens.

**1. Genetic Factors**
*   **Chromosomal Deletions:** Small chromosomal deletions can disrupt key developmental pathways. A classic example is the deletion of chromosome 22q11.2 in [[DiGeorge syndrome]], which leads to the abnormal development of the 4th bronchial arch and the derivatives of the 3rd and 4th pharyngeal pouches.
*   **Chromosomal Additions and Deletions:** Abnormalities involving whole chromosomes strongly predispose to CHD. Examples include Trisomy 13, Trisomy 15, Trisomy 18, [[Chromosomal Abnormalities|Trisomy 21]] (Down syndrome), and [[Turner syndrome]].

**2. Maternal and Environmental Risks**
*   Maternal infections, specifically [[Rubella]], are notorious for causing congenital cardiac anomalies.
*   Exposure to maternal alcohol consumption and certain teratogenic drugs during pregnancy.

> **Mnemonic for CHD Maternal Risks:** 
> **RAD** – **R**ubella, **A**lcohol, **D**rugs (Teratogens)

### Classification of Congenital Heart Diseases

Congenital cardiac anomalies are broadly classified based on anatomic findings and the direction of blood shunting (or the presence of obstruction) into four main categories:

#### I. Malpositions of the Heart
These are spatial or positional anomalies of the heart within the thoracic cavity.
*   **Dextrocardia:** A condition where the apex of the heart points to the right side of the chest instead of the left. 
*   This may be accompanied by **situs inversus**, a condition where all major visceral organs are transposed in a mirror image of their normal anatomical positions.

#### II. Left-to-Right Shunts (Acyanotic Congenital Heart Disease)
In these defects, oxygenated blood from the left side of the heart mixes with deoxygenated blood on the right side. Patients are initially acyanotic, but the increased pulmonary blood flow eventually leads to pulmonary volume overload and pulmonary hypertension.
*   **Atrial Septal Defect (ASD):** An abnormal opening in the interatrial septum allowing blood flow between the atria.
*   **[[Patent Foramen Ovale]] (PFO):** Failure of the foramen ovale to close after birth.
*   **[[Ventricular Septal Defect]] (VSD):** A defect in the interventricular septum, representing one of the most common congenital cardiac anomalies.
*   **[[Patent Ductus Arteriosus]] (PDA):** Failure of the ductus arteriosus to undergo normal physiological closure after birth.

*Clinical Complication Note:* Left-to-right shunts (like ASD, VSD, or PFO) can act as conduits for a **paradoxical embolism**, where venous emboli (e.g., from deep vein thrombosis) bypass the pulmonary circulation entirely and enter the systemic arterial circulation.

#### III. Right-to-Left Shunts (Cyanotic Congenital Heart Disease)
In these defects, poorly oxygenated blood from the right side of the heart bypasses the lungs and flows directly into the systemic circulation, leading to early clinical cyanosis.

> **Mnemonic for Cyanotic Heart Diseases:**
> Remember the **"T"s**: **T**etralogy of Fallot, **T**ransposition of the Great Arteries, **T**ricuspid Atresia, and **T**runcus Arteriosus. 

*   **[[Pathology/Jignotes/Heart/Tetralogy of Fallot|Tetralogy of Fallot]] (TOF):** The most common cyanotic CHD. 
*   **Transposition of the Great Arteries (TGA):** Abnormal spatial arrangement of the aorta and pulmonary artery.
*   **[[Tricuspid Atresia]]:** Absence or abnormal development of the tricuspid valve.
*   **Persistent Truncus Arteriosus:** Failure of the embryological truncus arteriosus to properly divide into the pulmonary trunk and aorta.

#### IV. Obstructive Lesions
These lesions involve abnormal narrowing of the cardiac chambers, valves, or major blood vessels, impending forward blood flow.

| Obstructive Lesion | Clinicopathological Features |
| :--- | :--- |
| **[[Pulmonary Stenosis]]** | The most common form of obstructive CHD, comprising approximately 7% of all CHDs. It may occur as an isolated defect or as part of Tetralogy of Fallot. |
| **Pulmonary Atresia** | Complete lack of communication between the right ventricle and the lungs. Blood is forced to bypass the right ventricle through an interatrial defect. |
| **[[Aortic Stenosis]] & Atresia** | Congenital narrowing of the aortic outflow tract that can occur in valvular, subvalvular, and supravalvular locations. |
| **Coarctation of the Aorta** | Structural narrowing or constriction of the aorta. |

> [!warning] Diagram Alert
> anatomical illustrations comparing a normal heart with the structural alterations seen in left-to-right shunts, right-to-left shunts, and obstructive congenital lesions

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
