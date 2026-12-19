---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 102
---

# Dermis

### Dermis (Histology)

The dermis or corium is the deep, vascular layer of the [[skin]] that lies immediately beneath the [[epidermis]]. Depending on the anatomical site, it is 15 to 40 times thicker than the epidermis and provides vital mechanical strength, metabolic support, and trophic maintenance to the overlying epithelial layers.

> [!warning] Diagram Alert
> cross section of skin showing the epidermis, papillary dermis, reticular dermis, and subcutaneous layer with associated appendages and blood vessels

#### Composition of the Dermis
The dermis is composed of an irregular, moderately dense [[connective tissue]]. Its physical properties vary with body region, age, and gender, but it universally contains three main matrix components:
1.  **Collagen fibers**: Predominantly Type I collagen and Type III collagen, providing immense tensile strength.
2.  **Elastic fibers**: Allowing the skin to stretch and recoil. 
3.  **Ground substance**: An amorphous, gel-like matrix consisting of [[glycosaminoglycans]], [[glycoproteins]], and bound water.

It also houses the epidermal appendages (such as hair follicles, [[sebaceous glands]], and [[sweat glands]]), as well as intricate networks of [[blood vessels]], lymphatic vessels, and nerve fibers.

#### Layers of the Dermis
The dermis is divided into two indistinctly separated zones: a superficial papillary layer and a deeper reticular layer.

**1. Papillary Layer**
*   **Location:** Immediately subjacent to the dermal-epidermal junction.
*   **Tissue Type:** [[Loose connective tissue]].
*   **Structural Features:** Forms blunt, finger-like projections called **dermal papillae** that interdigitate with reciprocal downward projections of the epidermis called **[[epidermal ridges]]** (or rete pegs). This interdigitation increases the surface area for strong mechanical anchorage and metabolic exchange. 
*   **Fibers:** Contains a delicate network of fine Type I collagen and Type III collagen fibers.
*   **Vascularity:** Highly vascularized, containing capillary loops that supply nutrients to the avascular epidermis.
*   **Anchorage:** Basal epidermal cells are anchored to the papillary dermis via hemidesmosomes, which attach to anchoring filaments in the basal lamina and subsequently to anchoring fibrils (Type VII collagen) extending into the papillary dermis.

**2. Reticular Layer**
*   **Location:** Deep to the papillary layer, merging inferiorly with the [[hypodermis]] (subcutaneous tissue).
*   **Tissue Type:** [[Dense irregular connective tissue]].
*   **Structural Features:** Thicker and notably less cellular than the papillary layer. 
*   **Fibers:** Consists mainly of thick, interwoven bundles of Type I collagen and coarse elastic fibers arranged in parallel lines. 
*   **Langer's lines (Cleavage lines):** The longitudinal and horizontal orientations of these collagen bundles form the natural tension lines of the skin. Surgical incisions made parallel to these lines heal with minimal scarring.

| Feature | Papillary Layer | Reticular Layer |
| :--- | :--- | :--- |
| **Position** | Superficial (contacts epidermis) | Deep (contacts hypodermis) |
| **Tissue Type** | Loose connective tissue | Dense irregular connective tissue |
| **Collagen Types** | Type I and Type III | Predominantly Type I |
| **Cellularity** | Highly cellular | Less cellular |
| **Key Structures** | Dermal papillae, Capillary loops, Meissner's corpuscles | Hair follicles, Sweat glands, [[Pacinian corpuscles]] |

*Mnemonic to remember the layers of the skin from superficial to deep:* **"Every Patient Requires Healing"** -> **E**pidermis, **P**apillary dermis, **R**eticular dermis, **H**ypodermis.

#### Cells of the Dermis
The dermis contains two major categories of cells: permanent residents and migrant cells from the immune system.

*   **Permanent Cells:**
    *   **Fibroblasts**: The main cell type of the human dermis. They synthesize all components of the extracellular matrix (collagen, elastin, ground substance).
    *   **Adipocytes**: Fat cells present in small clusters, becoming more numerous near the hypodermis.
    *   **Cells of the arrector pili muscle**: Small bands of [[smooth muscle]] associated with hair follicles.
*   **Migrant Cells:** Derived from hematopoietic stem cells in the bone marrow.
    *   **[[Macrophages]]**: Phagocytic cells that engulf debris and pathogens.
    *   **Mast cells**: Located near blood vessels; their granules contain histamine and heparin, mediating inflammatory and allergic reactions.
    *   **[[Lymphocytes]]** and **Plasma cells**: Mediate specific immune responses.
    *   **Dermal interstitial dendritic cells**: Capable of immune surveillance and antigen presentation.

#### Vascular and Nerve Supply
*   **Blood Supply:** The dermis contains two major vascular plexuses:
    1.  **Rete subpapillare (Papillary plexus):** Located just below the dermal papillae, giving rise to the capillary loops.
    2.  **Rete cutaneum (Reticular plexus):** Lies at the dermal-hypodermal junction.
    *   Abundant arteriovenous anastomoses help regulate body temperature by controlling blood flow to the surface.
*   **Innervation & [[Sensory receptors]]:** The dermis is richly supplied by autonomic and somatic nerve fibers.
    *   **[[Free nerve endings]]**: Detect pain, heat, and cold.
    *   **Meissner's corpuscles**: Located within the dermal papillae (especially in hairless skin like palms and soles); sensitive to light touch and texture.
    *   **Pacinian corpuscles**: Large, onion-like encapsulated receptors in the deep reticular layer and hypodermis; sensitive to deep pressure and vibration.
    *   **Ruffini corpuscles**: Elongated receptors detecting skin stretch and torque.

> [!warning] Diagram Alert
> detailed view of Meissner's corpuscle in a dermal papilla and a Pacinian corpuscle in the deep dermis

#### Embryological Origin of the Dermis
The dermis is formed by the condensation and differentiation of the [[mesenchyme]] underlying the surface ectoderm. Its origin varies by body region:
*   **[[Dermatomes]] (from somites):** Give rise to the dermis of the dorsal aspect of the head and trunk.
*   **[[Lateral plate mesoderm]]:** Forms the dermis of the limbs and the lateral/ventral aspects of the trunk.
*   **[[Neural crest cells]]:** Form the dermis of the face and the anterior aspect of the neck.

#### Applied Histology
*   **Keloids:** An abnormal, excessive proliferation of dermal connective tissue (collagen) during wound healing, leading to raised, firm scars that grow beyond the original wound boundaries.
*   **Striae gravidarum (Stretch marks):** Overstretching of the skin (e.g., during pregnancy or rapid weight gain) can cause rupture of the dermal elastic and collagen fibers, leading to linear hypopigmented or erythematous scars.
*   **Aging:** In older age, elastic fibers atrophy, cross-linking of collagen decreases, and ground substance diminishes, causing the skin to become wrinkled, less resilient, and more fragile.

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
