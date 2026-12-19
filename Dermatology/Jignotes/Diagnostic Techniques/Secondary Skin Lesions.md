---
status: pending
tags: []
subject: Dermatology
topic: Diagnostic Techniques
up: 9
Date: 2026-10-08
Time: 12:15
video link:
---

# Secondary Skin Lesions

Secondary skin lesions are morphological changes that occur as a consequence of the natural evolution of [[primary skin lesions]] or are created by extraneous factors such as scratching, regression, trauma, or infection. Identifying these modifications is a critical aspect of the dermatologic physical examination to correctly diagnose the underlying pathology. 

Below is the classification and description of various secondary skin lesions.

#### Scale
A scale represents the visible shedding or flake-like exfoliation of the stratum corneum of the skin. 
*   **Pathology:** Histologically, scaly lesions demonstrate hyperkeratosis and parakeratosis (retained nuclei in the stratum corneum). 
*   **Morphological Variants:**
    *   *Micaceous/Silvery scales:* Coarse, silvery sheets formed by the trapping of air between layers, classically seen in [[psoriasis]].
    *   *Branny/Furfuraceous scales:* Fine scaling, characteristically seen in [[tinea versicolor]] (also known as [[pityriasis versicolor]]).
    *   *Coarse scales:* Seen in [[Acute Eczematous Dermatitis|eczema]] and [[ichthyosis]].
    *   *Desquamation in sheets:* Seen in [[toxic epidermal necrolysis]], [[staphylococcal scalded skin syndrome]], and toxin-mediated infections like [[Streptococcal infections|scarlet fever]].

#### Crust
A crust is a yellow-brown, red, or black collection of dried [[Keratinocytes|keratin]], serum, [[blood]], or purulent exudate on the skin surface. 
*   **Clinical Example:** Golden or honey-colored crusts are the hallmark of impetigo contagiosa.
*   When a crust is removed, it typically reveals an underlying [[Secondary Skin Lesions#Erosion|erosion]] or ulcer.

#### Erosion
An erosion is defined as the complete or partial loss of the viable epidermis with no loss of the underlying dermis. 
*   **Characteristics:** Because the dermis is intact, erosions heal without leaving a [[Secondary Skin Lesions#Scar|scar]].
*   **Clinical Example:** Ruptured vesicles or bullae in immunobullous diseases like [[pemphigus vulgaris]] leave behind painful erosions.

#### Ulcer
An ulcer involves the destruction and focal loss of the [[epidermis]] and at least the upper dermis (or papillary dermis), sometimes extending into deeper subcutaneous tissues.
*   **Characteristics:** Because there is dermal destruction, ulcers invariably heal with scar formation.
*   **Clinical Assessment:**
    *   *Mnemonic for describing an ulcer:* **The 5 S's and 2 B's**. Always assess the **S**ite, **S**hape, **S**ize, **S**urface (floor), and **S**urrounding skin; as well as the **B**ase and **B**order (edge). 

#### Fissure
A fissure is a linear slit or cleavage extending into the epidermis and sometimes into the dermis. They often occur in areas of thickened, dry, or inelastic skin, such as the palms and soles in chronic eczema.

#### Excoriation
An [[Secondary Skin Lesions#Excoriation|excoriation]] is a linear erosion or shallow ulcer that is mechanically created, most commonly when the skin is scratched by the patient due to intense pruritus.

#### Sinus
A [[Secondary Skin Lesions#Sinus|sinus]] is a blind track or fistula in the skin connecting to a deeper suppurative cavity. 
*   **Clinical Pearl:** The opening (mouth) of the sinus should be carefully examined. For instance, an undermined and hyperpigmented sinus mouth strongly indicates a tubercular etiology, such as [[scrofuloderma]].

> [!warning] Diagram Alert
> Diagrammatic representation of the skin layers comparing an erosion (loss of epidermis only), ulcer (destruction into the dermis), fissure (linear slit), and sinus (blind track)

#### Scar
Scars are composed of new connective tissue that has replaced lost dermal or subcutaneous substance as part of the normal physiological reparative process following injury or disease.
*   **Morphology:** Scars are initially pink or violaceous, eventually becoming white and glistening (or occasionally hyperpigmented).
*   **Variants:** 
    *   *Atrophic scars:* Thin and depressed. 
    *   *Hypertrophic scars and Keloids:* Neoplastic overgrowths of fibrous elements.
*   **Diagnostic Value:** The pattern of scarring can be characteristic of specific diseases. For example, discoid lupus erythematosus causes prominent scarring as it resolves, whereas [[lichen planus]] rarely scars the skin (though both can cause scarring alopecia on the scalp).

#### Atrophy
[[Atrophy]] is the thinning of the skin, which can affect different compartments:
*   **Epidermal atrophy:** Clinically manifests as thin, shiny skin that may crinkle like cigarette paper, accompanied by a loss of normal skin surface markings. The skin is *not* depressed because the mass of the epidermis is relatively small. Example: Early [[leprosy]].
*   **Dermal atrophy:** Clinically manifests as an area of distinctly depressed skin, where it may even be possible to invaginate a finger into the defect.

#### Lichenification
Lichenification is a secondary response of the skin to repeated, long-term chronic rubbing and scratching.
*   **Morphology:** The skin becomes significantly thickened and leathery. The normal markings of the skin become highly exaggerated, forming a crisscross pattern and creating a mosaic composed of flat-topped, shiny, smooth quadrilateral facets.
*   **Clinical Examples:** It is the hallmark of [[lichen simplex chronicus]] (circumscribed neurodermatitis) and is also typically seen in chronic phases of [[atopic dermatitis]].
---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
