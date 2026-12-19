---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 360
---

# Morphology of Atherosclerosis

**Gross Morphology (Macroscopic Features)**
*   **Fatty Streaks**: These are early lesions that present as diffuse intimal thickening. They act as the forerunners in the evolution of atherosclerotic plaques and are associated largely with the ostia of branch vessels.
*   **Atheromatous Plaques**: The hallmark lesions of the disease are yellow-tan and are raised above the surrounding vessel wall. If a superimposed thrombus forms over an ulcerated plaque, the lesion will appear red-brown.
*   **Distribution & Coalescence**: The plaques vary in size but can coalesce to form larger, continuous masses. The lesions are typically patchy and rarely circumferential; therefore, on cross-section, the involved arterial wall appears eccentric.
*   **Common Sites of Involvement**: The disease most often and most severely affects elastic arteries (e.g., abdominal aorta, carotid arteries, and iliac arteries) and large- to medium-sized muscular arteries (e.g., coronary arteries, cerebral arteries, and popliteal arteries).

> [!warning] Diagram Alert
> gross appearance of an aorta showing fatty streaks and raised yellow-tan eccentric atheromatous plaques

---

**Microscopic Features**
Atherosclerotic plaques possess four principal microscopic components:
1.  **Cells**: A variable mixture of smooth muscle cells (SMCs), [[macrophages]], and [[T lymphocytes]].
2.  **Extracellular Matrix (ECM)**: Composed of [[Alveolar-Capillary Membrane|collagen]], elastic fibers, and [[Mucopolysaccharides#Proteoglycans|proteoglycans]].
3.  **Lipids**: Both intracellular and extracellular accumulation of lipids (primarily [[cholesterol]] and cholesterol esters).
4.  **Calcifications**: Often seen in later-stage plaques in the form of dystrophic calcification.

*Mnemonic for Plaque Components:* **CELL**
*   **C**ells (smooth muscle cells, macrophages, T lymphocytes)
*   **E**CM (collagen, elastin, proteoglycans)
*   **L**ipids (cholesterol)
*   **L**ate calcifications

---

**Structure of an Atheromatous Plaque**
The typical architecture of an atheroma from the luminal side to the deep vessel wall is organized into distinct zones:
*   **Fibrous Cap**: The superficial luminal part of the plaque. It is covered by [[Mechanisms maintining Fluidity of Blood|endothelium]] and is composed of smooth muscle cells and relatively dense collagen.
*   **Shoulder Region**: Situated beneath and to the sides of the cap, this is a highly cellular area containing macrophages, T lymphocytes, and smooth muscle cells.
*   **Necrotic Core**: Located deep to the fibrous cap. It contains lipid, cellular debris from dead cells, foam cells (lipid-laden macrophages and SMCs), [[Coagulation Cascade)|fibrin]], organizing thrombus, and other plasma proteins. The cholesterol content frequently aggregates into crystalline structures known as cholesterol clefts (which wash out during routine tissue processing, leaving empty cleft-like spaces).

> [!warning] Diagram Alert
> cross-sectional schematic of a blood vessel showing an eccentric atherosclerotic plaque with a fibrous cap, cellular shoulder, and central necrotic core containing cholesterol clefts and foam cells

---

**Complicated Plaques**
As [[atherosclerosis]] progresses, fully-developed atheromatous plaques undergo secondary pathologic changes termed complicated lesions, which account for the most serious clinical consequences.
These changes include:
*   **Calcification**: Calcium salts deposit in the necrotic area and the soft lipid pool deep in the thickened intima, making the diseased intima crack like an eggshell upon incision.
*   **Plaque Rupture, Ulceration, or Erosion**: Disruption of the plaque surface exposes highly thrombogenic factors to the bloodstream, resulting in acute thrombus formation and vascular occlusion.
*   **Hemorrhage**: Bleeding into the atheroma can rapidly expand the plaque's volume, further compromising the vessel lumen.
*   **Aneurysmal Dilation**: The growing plaque can compress the underlying tunica media, leading to medial degeneration and weakening, which predisposes to the formation of an [[aneurysm]].
*   **[[Thrombosis]]**: Superimposed coagulation forming a thrombus that can partially or completely occlude the vessel, or dislodge to cause an [[embolism]].

*Mnemonic for Complicated Plaques:* **CRATH**
*   **C**alcification
*   **R**upture / Ulceration
*   **A**neurysmal dilation
*   **T**hrombosis
*   **H**emorrhage

---

**Plaque Stability: Stable vs. Vulnerable Plaques**
The clinical outcome heavily relies on the morphological stability of the plaque.

| Feature | Stable Plaque | Vulnerable Plaque (Unstable) |
| :--- | :--- | :--- |
| **Fibrous Cap** | Thick and dense | Thin cap |
| **Lipid Core** | Minimal lipid accumulation | Large lipid core |
| **Inflammation** | Little to minimal inflammation | Relatively dense inflammatory infiltrates |
| **Clinical Risk** | Tends to cause chronic ischemia/stenosis | Highly prone to rupture, leading to sudden cardiac death or acute thrombus |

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
