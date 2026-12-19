---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 432
---

# Chronic Pericarditis

**Overview**
Chronic pericarditis is a prolonged inflammatory condition of the pericardium (the fibroserous sac enclosing the heart). It typically represents a healed, fibrotic, or chronic infectious stage following an episode of acute inflammation or specific systemic diseases. 

> [!warning] Diagram Alert
> Gross appearance of the heart and pericardium comparing chronic adhesive pericarditis and chronic constrictive pericarditis

**Classification**
Based on morphological and etiologic characteristics, chronic pericarditis is classified into four major distinct types:

| Types of Chronic Pericarditis | Descriptive Features |
| :--- | :--- |
| **Tuberculous pericarditis** | Chronic granulomatous infection of the pericardium caused by *[[Mycobacterium tuberculosis]]*. |
| **Chronic adhesive pericarditis** | Characterized by fibrous adhesions binding the visceral and parietal layers of the pericardial sac together. |
| **Chronic constrictive pericarditis** | The pericardium forms a dense, rigid fibrous shell around the heart, severely restricting diastolic expansion. |
| **Pericardial plaques** | Localized, smooth, pearly-white fibrous thickenings on the epicardial surface, also referred to as **milk spots** or **soldiers' spots**. |

> **Mnemonic:** Remember the acronym **TACP** to confidently recall the 4 main types:
> **T** - Tuberculous pericarditis
> **A** - Adhesive pericarditis
> **C** - Constrictive pericarditis
> **P** - Pericardial plaques

**Pathophysiology and Clinical Correlations**
*   **[[Right-Sided Heart Failure]]:** Chronic constrictive pericarditis is a critical, though relatively rare, underlying cause of right-sided heart failure. The rigid pericardial sac impedes proper right ventricular filling during diastole, leading to backward failure and systemic venous congestion.
*   **Systemic Amyloidosis:** Systemic conditions such as [[amyloidosis]] can extensively involve the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]]. The deposition of amyloid proteins can lead to restricted ventricular function, [[congestive cardiac failure]], and clinical presentations mimicking or resulting in constrictive pericarditis.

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
