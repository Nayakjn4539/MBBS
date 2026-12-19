---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 375
---

# Thromboangiitis Obliterans

### Thromboangiitis Obliterans ([[Thromboangiitis Obliterans|Buerger's Disease]])

**Thromboangiitis Obliterans** (often referred to as **Buerger's Disease**) is a distinctive, segmental, thrombosing, acute and chronic inflammation of medium-sized arteries and small-sized arteries, primarily affecting the extremities. A unique feature of this vasculitis is its tendency to extend into adjacent veins and nerves.

#### Etiology and Risk Factors
*   **Age and Gender:** Predominantly affects young to middle-aged males, typically presenting before the age of 40.
*   **Smoking History:** There is an overwhelmingly strong association with heavy cigarette smoking; the condition is practically exclusive to smokers.
*   **Genetic Predisposition:** Strongly associated with specific Human Leukocyte Antigens, particularly HLA-B5 and HLA-A9.

#### Clinical Features
The clinical presentation is closely tied to the progressive ischemia and nerve involvement in the extremities:
*   **Intermittent Claudication:** Cramping pain in the calves or feet induced by exercise and relieved by rest, due to vascular insufficiency.
*   **Severe Rest Pain:** Occurs due to the neural involvement (ischemic neuropathy) and distinguishes it from many other forms of peripheral artery disease.
*   **Tissue Necrosis:** Progression to ulcerations and frank [[Gangrene]] of the digits (fingers and toes) is a hallmark of advanced disease.

#### Pathological Morphology
The histopathological evaluation (biopsy) of the affected vessels reveals highly characteristic changes:
*   **Vessels Involved:** Primarily affects medium-sized arteries and small-sized arteries, with contiguous involvement of adjacent veins and nerves.
*   **[[Granulomatous Inflammation]]:** The vessel wall and the thrombus are infiltrated by an inflammatory response containing [[lymphocytes]], [[macrophages]], and occasionally giant cells.
*   **Neutrophilic Micro-abscesses:** The pathognomonic diagnostic feature is the presence of small micro-abscesses composed of [[Leukocyte Classification#Neutrophils|neutrophils]] embedded within the thrombus or the inflamed vessel wall.

> [!warning] Diagram Alert
> Microscopic section of a medium-sized artery showing a luminal thrombus that contains characteristic neutrophilic micro-abscesses. The surrounding vessel wall shows granulomatous inflammation extending outward to engulf the adjacent vein and peripheral nerve.

#### Summary of Inflammatory Cell Profile
The cellular infiltrate in Thromboangiitis Obliterans is specific and requires the presence of certain cell types to confirm the diagnosis.

| Cell Type | Presence in Lesion |
| :--- | :--- |
| **Neutrophils** | **Required** (form characteristic micro-abscesses) |
| **Lymphocytes** | Present |
| **Macrophages** | Present |
| **[[Eosinophil Structure and Function\|Eosinophils]]** | Variable / ± |
*Data derived from the inflammatory profile of primary forms of vasculitis.*

> **Mnemonic for Buerger's Disease:** 
> **"SMOKER"**
> **S** - **Smoking** etiology (absolute requirement)
> **M** - **Medium-sized arteries** and **Micro-abscesses** (Neutrophilic)
> **O** - **Obliterans** (Thromboangiitis obliterans)
> **K** - **Kills** digits (**Gangrene**)
> **E** - **Extremities** affected (intermittent claudication)
> **R** - **Rest pain** (due to contiguous **nerve** and **vein** involvement)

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
