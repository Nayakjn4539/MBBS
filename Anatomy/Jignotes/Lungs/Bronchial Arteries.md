---
status: pending
tags: []
subject: Anatomy
topic: Lungs
up: 507
---

# Bronchial Arteries

**Bronchial arteries** are small, variable blood vessels that serve a crucial role in the respiratory system by supplying oxygenated blood and nutrition to the [[bronchial tree]] and the supporting pulmonary tissue. 

#### Origin and Distribution
While the pulmonary arteries bring deoxygenated blood to the lungs for gas exchange, the bronchial arteries deliver systemic arterial blood. Their number, size, and specific origin can vary, but the most typical anatomical arrangement is summarized below:

| Feature | Right Bronchial Artery | Left Bronchial Arteries |
| :--- | :--- | :--- |
| **Number** | Usually **one** | Usually **two** (upper and lower) |
| **Origin** | Arises from the **third right posterior intercostal artery** | Both arise directly from the **descending thoracic aorta** |
| **Specific Level** | Variable | **Upper:** Opposite the 5th thoracic (T5) vertebra <br>**Lower:** Just below the left principal bronchus |

> **Mnemonic:** 
> **1 R**ight from the **I**ntercostal, **2 L**efts from the **A**orta (**1 RI, 2 LA**)

#### Course and Relations at the Hilum
* The bronchial arteries enter the lung via the root of the lung at the hilum.
* Within the lung root, the bronchial arteries and veins are situated along the **posterior walls** of the principal bronchi. 

#### Anastomoses and Clinical Significance
* **Precapillary Anastomoses:** There are extensive precapillary connections between the systemic bronchial arteries and the pulmonary arteries within the lungs. 
* **Clinical Importance:** In the presence of certain pulmonary or cardiovascular diseases that obstruct either the pulmonary or bronchial blood flow, these anastomotic connections actively **enlarge** to compensate and maintain blood supply to the lung tissues.

#### Associated Venous Drainage
* The deoxygenated blood from the first and second divisions of the bronchi is drained by the **bronchial veins** (usually two on each side).
* **Right bronchial veins** drain into the **[[azygos vein]]**.
* **Left bronchial veins** drain into the **hemiazygos vein**.
* *Note:* The rest of the blood delivered by the bronchial arteries to the deeper lung parenchyma is largely returned to the heart via the pulmonary veins.

> [!warning] Diagram Alert
> Origin and course of the right and left bronchial arteries from the descending thoracic aorta and posterior intercostal arteries, showing their entry into the lung hilum posterior to the bronchi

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
