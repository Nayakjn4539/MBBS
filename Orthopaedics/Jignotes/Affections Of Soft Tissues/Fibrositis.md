---
status: pending
tags: []
subject: Orthopaedics
topic: Affections Of Soft Tissues
up: 104
---

# Fibrositis

### Definition
Fibrositis is a **non-specific condition** characterized by pain in certain muscles, accompanied by tenderness when the affected muscles are gripped. It is essentially a **localized disorder**, distinct from generalized conditions like [[Fibromyalgia]].

### Clinical Features
The condition presents with specific local findings in the soft tissues:
*   **Pain:** The patient complains of pain in specific muscle groups.
*   **Tenderness:** Marked tenderness is elicited when the affected muscle belly is gripped or pressed.
*   **Nodules:** Small, firm, palpable **nodules** are often found within the muscle. These nodules are considered to be trigger points.
*   **Lack of Objective Signs:** Apart from the tenderness and palpable nodules, there are usually no other objective signs (swelling, redness, or radiological changes are absent).

### Common Sites of Involvement
The condition most frequently affects the muscles of the upper back and neck:
*   Trapezius muscle
*   Spinal muscles (Paravertebral muscles)

> [!warning] Diagram Alert
> anatomical diagram of the upper back showing the trapezius muscle and paraspinal muscles, highlighting common locations of trigger points/nodules

### Differential Diagnosis: Fibrositis vs. Fibromyalgia
It is crucial to differentiate Fibrositis from Fibromyalgia. While both involve soft tissue pain, their scope and systemic associations differ significantly.

| Feature | Fibrositis | Fibromyalgia |
| :--- | :--- | :--- |
| **Distribution** | **Localized** disorder (specific muscles) | **Widespread/Generalized** disease (affecting both sides, above and below waist) |
| **Duration** | Variable | Lasts more than 3 months |
| **Tender Points** | Localized nodules (trigger points) | Multiple tender points (at least 11/18 specific sites) |
| **Systemic Symptoms** | Absent | Associated with [[irritable bowel syndrome]], headache, [[dysmenorrhea]], chronic fatigue syndrome |
| **Etiology** | Non-specific, localized muscular irritation | Proposed to be part of fatigue syndrome or central sensitization |

### Treatment
The management is primarily conservative and local:
1.  **Ultrasonic therapy:** Often provides relief from localized pain and muscle tightness.
2.  **Local steroid infiltration:** Injection of [[hydrocortisone]] into the tender nodules/trigger points can be effective in alleviating symptoms.
3.  **Physiotherapy:** Local heat and massage may be beneficial.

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
