---
status: Done
tags: []
subject: Dermatology
topic: Structure And Function Of Skin
up: 2
---
# Dermo-epidermal Junction (Basement Membrane Zone)
The dermo-epidermal junction (DEJ), also known as the basement membrane zone (BMZ), is a highly specialized attachment interface located between the basal keratinocytes of the [[epidermis]] and the papillary dermis. 

#### Core Functions
1. **Adhesion**: Attaches the epidermis firmly to the underlying dermis.
2. **Structural Support**: Provides a scaffold and mechanical support for the epidermis.
3. **Permeability Barrier**: Regulates the transfer of nutrients, fluids, and cells across the epidermal-dermal interface.

#### Histological Appearance
* **Light Microscopy**: Appears as a thin, homogenous, magenta-colored linear band when stained with the periodic acid-Schiff stain (PAS). 
* **Electron Microscopy**: Ultrastructural evaluation reveals a complex four-layer arrangement.

> [!warning] Diagram Alert
> Cross section of the dermo-epidermal junction highlighting the four ultrastructural layers hemidesmosomes lamina lucida lamina densa and sublamina densa with their respective proteins
![Dermo-epidermal junction](https://nyscc.org/wp-content/uploads/2023/01/NYSCC-DEJ-blog-figure-1.png)

---
### Ultrastructural Layers and Molecular Components #marrow
From the outermost (epidermal side) to the innermost (dermal side), the basement membrane zone is composed of four distinct ultrastructural components:
#### 1. Hemidesmosome-Keratin Intermediate Filament Complex
Located at the plasma membranes of the basal cells. It attaches the intracellular keratin intermediate filaments to the extracellular matrix.
* **Major Components**: 
  * Keratin 5 and Keratin 14 (intracellular filaments).
  * BP230 (also known as bullous pemphigoid antigen 1 or BPAG1).
  * BP180 (also known as bullous pemphigoid antigen 2, BPAG2, or Type XVII collagen).
#### 2. Lamina Lucida
An electron-lucent (pale) zone immediately beneath the basal cells, measuring approximately 40 nm in thickness.
* **Major Components**: 
  * Laminin (particularly Laminin 332 / Laminin 5/ Laminin 1), which forms anchoring filaments traversing this clear space.
  * Extracellular domains of BP180 (BPAG2).
#### 3. Lamina Densa (Basal Lamina)
An electron-dense, continuous layer situated beneath the lamina lucida, measuring approximately 40 nm in thickness. It is primarily synthesized by the basal cells of the epidermis.
* **Major Component**: 
  * Type IV collagen (serves as the major structural meshwork).
#### 4. Sublamina Densa (Fibrous Zone)
The deepest layer that merges with the papillary dermis. 
* **Major Components**: 
  * Anchoring fibrils, which loop around dermal collagen to secure the lamina densa to the underlying dermis.
  * The primary constituent of these anchoring fibrils is Type VII collagen.
  * Also contains Type III collagen and various dermal microfibrils.

---
### Clinical Pathology: Blistering Dermatoses #pgderm 
Defects or autoimmune attacks against specific proteins within the dermo-epidermal junction result in varied subepidermal immunobullous disorders or inherited mechanobullous disorders.

| Ultrastructural Layer     | Molecular Defect / Target Antigen     | Associated Disease                                                                                                                       |
| :------------------------ | :------------------------------------ | :--------------------------------------------------------------------------------------------------------------------------------------- |
| **Hemidesmosome Complex** | BP230 (BPAG1), BP180 (BPAG2)          | Bullous pemphigoid                                                                                                                       |
| **Hemidesmosome Complex** | Keratin 5 and Keratin 14              | Epidermolysis bullosa simplex (Basal form)                                                                                               |
| **Lamina Lucida**         | Laminin 332, BP180                    | Cicatricial pemphigoid (Mucous membrane pemphigoid), Pemphigoid gestationis, Linear IgA bullous dermatosis                               |
| **Lamina Lucida**         | Laminin 332, Type XVII collagen       | Junctional epidermolysis bullosa                                                                                                         |
| **Lamina Densa**          | Type IV collagen                      | (Not typically a primary target for blistering, but involved in renal/systemic basement membrane diseases like [[Goodpasture syndrome]]) |
| **Sublamina Densa**       | Type VII collagen (Anchoring fibrils) | [[Epidermolysis bullosa acquisita]], Dystrophic epidermolysis bullosa                                                                    |

---

### Mnemonics for Exam Preparation

> **Mnemonic for the Layers of the BMZ (Top to Bottom):**
> **H**appy **L**ittle **L**adybugs **S**ing
> * **H**emidesmosomes
> * **L**amina lucida
> * **L**amina densa
> * **S**ublamina densa

> **Mnemonic for Collagen Types in the BMZ:**
> * "**Four** is on the **Floor**" → Type IV collagen makes up the dense floor (Lamina densa).
> * "**Seven** secures the **Cellar**" → Type VII collagen makes up the anchoring fibrils plunging deep into the dermal cellar (Sublamina densa).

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
