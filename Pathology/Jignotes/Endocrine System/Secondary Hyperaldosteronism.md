---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 894
---

# Secondary Hyperaldosteronism

### Definition
Secondary hyperaldosteronism is a clinical syndrome characterized by excessive [[aldosterone]] secretion occurring secondary to an extra-adrenal cause. Unlike primary hyperaldosteronism (where the adrenal gland autonomously overproduces the hormone), the excessive release of aldosterone in this condition is strictly driven by the overactivation of the renin-angiotensin system.

### Pathophysiology
The core mechanism revolves around the body's physiological perception of decreased intravascular volume or decreased blood flow specifically to the kidneys:
1. A primary trigger, such as decreased renal perfusion or arterial hypovolaemia, stimulates the kidneys.
2. This reduced perfusion leads to a marked increase in the release of plasma renin.
3. Elevated renin triggers the cascade that ultimately stimulates the [[adrenal cortex]] to release large amounts of aldosterone.
4. Excessive aldosterone acts on the renal tubules, promoting sodium retention and concurrent potassium excretion.
5. This sequence of events manifests clinically as [[Systemic hypertension|hypertension]] combined with hypokalaemia.

> [!warning] Diagram Alert
> flowchart showing decreased renal perfusion leading to increased plasma renin and subsequent release of aldosterone in secondary hyperaldosteronism

### Etiology and Causes
Any underlying pathology that decreases renal blood flow or creates a state of effective hypovolaemia can trigger secondary hyperaldosteronism. The major causes include:
*   **Vascular/Renal Causes:** Decreased renal perfusion due to [[Renal Artery Stenosis]] or arteriolar nephrosclerosis.
*   **Systemic Oedematous States:** Arterial hypovolaemia and oedema states resulting from reduced effective circulating volume, such as [[congestive cardiac failure]] and hepatic cirrhosis.
*   **Hormonal Alterations:** Normal physiological states like pregnancy and conditions leading to increased oestrogen levels.

**Mnemonic to remember the Causes:**
Think **C-R-A-M-P**
*   **C**irrhosis (Hepatic)
*   **R**enal artery stenosis
*   **A**rteriolar nephrosclerosis
*   **M**yocardial failure (congestive cardiac failure)
*   **P**regnancy (and other high-oestrogen states)

### Clinical Features and Laboratory Findings
*   **Hypertension:** Secondary to the sodium and water retention induced by aldosterone.
*   **Hypokalaemia:** Resulting from excessive urinary potassium loss.
*   **Increased plasma renin activity:** This is the critical laboratory finding that indicates the extra-adrenal activation of the renin-angiotensin system.

### Distinguishing Primary vs. Secondary Hyperaldosteronism
To clearly identify the underlying pathology, clinicians heavily rely on the correlation between aldosterone and plasma renin levels:

| Feature | [[Primary hyperaldosteronism]] | Secondary hyperaldosteronism |
| :--- | :--- | :--- |
| **Pathologic Basis** | Autonomous overproduction (e.g., Conn syndrome) | Extra-adrenal trigger |
| **Aldosterone levels** | Increased | Increased |
| **Plasma renin activity** | **Decreased** (Suppressed by negative feedback) | **Increased** (Driving the pathology) |
| **Primary Effect** | Hypertension and Hypokalaemia | Hypertension and Hypokalaemia |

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
