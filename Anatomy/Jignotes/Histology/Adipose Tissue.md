---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 71
---

# Adipose Tissue

### General Aspects of Adipose Tissue

Adipose tissue is a specialized type of [[connective tissue]] that functions primarily to synthesize and store fat. 

*   It is composed predominantly of cells known as adipocytes (also called lipocytes or fat cells).
*   While individual adipocytes can be found scattered within [[loose connective tissue]], large aggregations of these cells constitute proper adipose tissue.
*   The tissue is highly vascular and typically partitioned into smaller lobules by fibrous septa that carry a network of [[blood vessels]] and nerves.

Based on the morphological structure of the cells, their color, and their distinct functions, adipose tissue is classified into two major categories:
1.  **[[White adipose tissue]]** (or **Yellow adipose tissue**)
2.  **Brown adipose tissue**

---

### 1. White / Yellow Adipose Tissue (Unilocular Adipose Tissue)

This is the most common type of fat in the adult human body, characterized by its whitish or yellowish color.

#### Histological Structure
*   It consists of **unilocular adipocytes**, which are large, spherical, or polyhedral cells averaging 50 $\mu$m in diameter.
*   The [[cytoplasm]] contains a single, massive lipid droplet composed mainly of glycerol esters of oleic, palmitic, and stearic acids. 
*   This large lipid mass is *not* enclosed by a membrane and forcefully pushes the nucleus and the remaining cytoplasm to the extreme periphery of the cell.
*   This specific peripheral displacement of the flattened [[nucleus]] gives the cell a classic **signet ring appearance**.
*   The thin peripheral rim of cytoplasm contains sparse [[mitochondria]], cytoskeletal filaments, and rough [[endoplasmic reticulum]].

#### Staining Characteristics
*   **Routine H&E staining:** During routine tissue preparation, organic solvents (like xylene and benzene) dissolve the lipids. Consequently, the cells exhibit an empty, clear appearance outlined by a thin rim of cytoplasm with a flat, eccentric nucleus.
*   **Special Stains:** To accurately visualize the lipid droplets, fresh frozen sections must be used. Specialized stains include **Sudan black B**, **Oil red O**, and **Nile blue sulfate**.

#### Locations
*   Subcutaneous tissue (forming the [[hypodermis]] or panniculus adiposus).
*   Surrounding vital organs such as the [[kidneys]] (perirenal fat).
*   [[Greater omentum]], mesenteries, and the retroperitoneal space.
*   Retro-orbital fat located behind the eyeball.
*   The mammary pad of fat in the female breast.
*   Yellow bone marrow.
*   Deep to the plantar skin (soles of the feet) and palms of the hands.

#### Functions
*   Acts as the body's primary energy storage reservoir.
*   Provides thermal insulation to prevent heat loss, particularly in the subcutaneous tissue.
*   Serves as a mechanical shock-absorber and protective cushion for vital organs.

---

### 2. Brown Adipose Tissue (Multilocular Adipose Tissue)

This specialized tissue is highly abundant in newborn babies but progressively decreases as the individual matures into adulthood.

#### Histological Structure
*   Composed of **multilocular adipocytes**, which are notably smaller than unilocular adipocytes.
*   Instead of a single fat mass, the cytoplasm contains multiple small lipid droplets.
*   The nucleus is round and eccentrically placed, but it is *not* flattened against the cell membrane.
*   Contains numerous mitochondria, which, along with a rich vascular supply, impart the characteristic brownish color to the tissue.

#### Staining Characteristics
*   **Routine H&E staining:** Because the multiple small lipid droplets are washed out during processing, the cytoplasm takes on a highly distinctive **foamy appearance**.

#### Locations
*   Predominantly found in newborns.
*   In adults, localized remnants are restricted to the back, neck, scapular region, and the posterior abdominal wall.

#### Functions
*   Mainly responsible for [[thermogenesis]] (the generation of heat) via rapid lipid breakdown.
*   Vital for preventing excessive heat loss and maintaining [[thermoregulation]] in neonates adapting to the extrauterine environment.

---

### Summary Comparison

| Feature | White Adipose Tissue (Yellow Fat) | Brown Adipose Tissue |
| :--- | :--- | :--- |
| **Cell Type** | Unilocular adipocytes | Multilocular adipocytes |
| **Cell Size** | Larger | Smaller |
| **Lipid Distribution** | Single, large lipid droplet | Multiple, small lipid droplets |
| **Nucleus** | Flattened, pushed to the extreme periphery | Round, eccentrically placed |
| **Mitochondria** | Few | Numerous |
| **H&E Appearance** | Empty (signet ring appearance) | Foamy cytoplasm |
| **Primary Function** | Energy storage, thermal insulation, shock absorption | Thermogenesis, thermoregulation |
| **Distribution** | Widespread throughout the adult body | Abundant in newborns; restricted in adults |

---

> [!warning] Diagram Alert
> histological structure of unilocular versus multilocular adipocytes showing lipid droplets and nucleus position

---

### Mnemonic for Brown Adipose Tissue Locations in Adults

To remember where Brown Adipose Tissue remnants are located in adults, think of the word **BROWN**:
*   **B**ack
*   **R**ear (posterior abdominal wall)
*   **O**ver the neck
*   **W**ing (scapular region)
*   **N**eonates (mostly found here)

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
