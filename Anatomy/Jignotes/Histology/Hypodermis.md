---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 103
---

# Hypodermis

### Hypodermis (Subcutaneous Tissue)

The hypodermis, also clinically referred to as the subcutaneous tissue or [[superficial fascia]], is the deepest layer of the integumentary system. It lies immediately deep to the [[dermis]] of the [[skin]] and anchors it to underlying structures such as the [[deep fascia]], [[aponeuroses]], and [[skeletal muscle]]. 

> [!warning] Diagram Alert
> Cross-section of skin highlighting the hypodermis layer showing adipose tissue lobules Pacinian corpuscles and penetrating blood vessels

#### Histological Composition
The hypodermis is highly variable in thickness depending on the anatomical region and the nutritional state of the individual. It is histologically composed of the following elements:

*   **[[Loose Connective Tissue]]:** Forms a loose, highly flexible supportive framework that allows for the movement of the overlying skin.
*   **[[Adipose Tissue]]:** Contains abundant adipocytes (fat cells). These are predominantly unilocular adipocytes filled with a single large lipid droplet, composing yellow adipose tissue (or [[white adipose tissue]]). This fatty layer is anatomically referred to as the panniculus adiposus.
*   **Neurovascular Structures:** The main trunks of the subcutaneous nerves, [[blood vessels]] (arteries and veins), and lymphatic vessels travel through the hypodermis. These major trunks are predominantly found in the deepest layer of the hypodermis, where the adipose tissue is comparatively sparse.
*   **Sensory Receptors:** Houses specialized [[mechanoreceptors]], most prominently the [[Pacinian corpuscles]]. On histological sectioning, Pacinian corpuscles are large, oval structures resembling the hemisection of an onion, consisting of a central nerve ending surrounded by concentric lamellae of flattened supporting cells. They are responsible for detecting deep pressure and vibration sense.
*   **Skin Appendages:** While mostly located in the dermis, the base of deeply penetrating hair follicles and the coiled secretory portions of apocrine sweat glands (such as those in the [[axilla]] and mons pubis) frequently extend into the hypodermis. 
*   **Striated Muscle Remnants:** In specific regions, the hypodermis contains a layer of subcutaneous striated muscle known as the panniculus carnosus. Human examples of the panniculus carnosus include:
    *   Platysma muscle in the neck
    *   Dartos muscle in the [[scrotum]]
    *   Palmaris brevis muscle in the hand
    *   Muscles of facial expression

#### Functions of the Hypodermis
*   **Mobility:** The loose nature of the connective tissue mediates the increased mobility of the skin over underlying musculoskeletal structures.
*   **Thermal Insulation:** The thick panniculus adiposus acts as an excellent biological insulator, preventing rapid heat loss from the body.
*   **Shock Absorption:** The compressible adipose tissue serves as a cushion and shock absorber against mechanical trauma.
*   **Energy Storage:** The adipocytes constitute a primary depot for metabolic energy storage in the form of triglycerides.

> **Mnemonic:** To remember the core functions of the hypodermis, think of **MICE**:
> **M**obility of skin
> **I**nsulation (thermal)
> **C**ushioning (shock absorption)
> **E**nergy storage

#### Clinical Correlates
*   **Subcutaneous Injections:** Because the hypodermis consists of a loose connective tissue network and possesses a rich vascular supply, it is an ideal anatomical site for the administration of subcutaneous drugs (e.g., [[insulin]], [[heparin]]) and for the rapid absorption of lipid-soluble medications.
*   **[[Edema]]:** In conditions involving fluid overload or increased vascular permeability (e.g., allergic reactions mediated by [[histamine]]), excess tissue fluid accumulates rapidly within the loose extracellular spaces of the hypodermis, manifesting as generalized or localized edema. 
*   **[[Obesity]] and Skin Folds:** The adipose tissue in the hypodermis is the primary site of fat accumulation in obesity. 

#### Dermis vs. Hypodermis

| Feature | Dermis | Hypodermis |
| :--- | :--- | :--- |
| **Primary Tissue Type** | [[Dense irregular connective tissue]] (reticular layer) & Loose connective tissue (papillary layer) | Loose connective tissue & Adipose tissue |
| **Major Cell Types** | Fibroblasts, [[Macrophages]], Mast cells | Unilocular adipocytes, Fibroblasts |
| **Sensory Receptors** | Meissner's corpuscles, Ruffini corpuscles, [[Free nerve endings]] | Pacinian corpuscles |
| **Vascularity** | Extensive capillary loops and subpapillary plexuses | Houses main trunks of blood vessels and lymphatic vessels |
| **Primary Function** | Tensile strength, structural integrity, thermoregulation (capillaries) | Insulation, energy storage, skin mobility, shock absorption |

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
