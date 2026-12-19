---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 498
---

# Morphology of Skin Lesions

## Primary Skin Lesions
*Primary skin lesions are the initial morphological changes that manifest on the skin.*

*   **Macule**: A circumscribed area of altered skin color without any change in consistency (it remains flat with the skin surface). Macules can present as:
    *   **Hyperpigmented** (e.g., café au lait macule)
    *   **Hypopigmented** (e.g., early lesions of [[leprosy]])
    *   **Depigmented** (e.g., [[vitiligo]])
    *   **Erythematous** (e.g., drug rash)
*   **Papule**: A small, solid, elevated skin lesion measuring less than 0.5 cm in diameter, with the major part projecting above the skin. Based on their structural shape, papules can be:
    *   **Dome-shaped** (e.g., [[trichoepithelioma]])
    *   **Flat-topped** (e.g., verruca plana or [[lichen planus]])
    *   **Conical** (e.g., [[condyloma acuminata]])
    *   **Filiform** (e.g., filiform warts)
    *   **Umbilicated** with a central crater (e.g., [[molluscum contagiosum]])
    *   **Verrucous** with multiple closely packed firm elevations (e.g., verrucous warts)
*   **Nodule**: A circumscribed, solid, elevated skin lesion that is greater than 0.5 cm in size, with the major part situated deep in the skin.
*   **Plaque**: An area of altered skin consistency where the surface area is distinctly greater than its depth. A plaque can be elevated, depressed, or completely flat.
*   **Blister**: A circumscribed, elevated, and superficial fluid-filled cavity on the skin.
    *   **Vesicle**: A small blister measuring $\le$ 0.5 cm in diameter.
    *   **Bulla**: A large blister measuring > 0.5 cm in diameter.
*   **Pustule**: An elevated, pus-filled lesion.
*   **Wheal**: An evanescent, pale or erythematous raised lesion with a surrounding flare of erythema, which typically disappears within 24–48 hours. It is characteristic of [[urticaria]] and is caused by the release of [[histamine]] resulting in acute dermal edema.
    *   If the edema extends deeper into the subcutis, the swelling is termed **[[angioedema]]**.
    *   If the wheals form in a linear pattern following trauma, pressure, or scratching, the phenomenon is called **dermographism**.

## Secondary Skin Lesions
*Secondary skin lesions evolve from primary lesions due to external factors like scratching, trauma, infection, or the natural progression and healing of the disease.*

*   **Scale**: A sheet of adherent corneocytes (flakes of the stratum corneum) in the process of being shed. Clinical examples include:
    *   Silver, easily detachable flakes seen in [[psoriasis]]
    *   Fine, branny scales typical in [[pityriasis versicolor]]
    *   Fish-like scales prominent in [[ichthyosis]]
*   **Crust**: Formed when serum, blood, or pus desiccates and dries on the skin surface. It physically consists of a mixture of serum and scale, sometimes containing [[Red Cells|erythrocytes]] and [[Functions of Blood\|leukocytes]].
*   **Erosion**: A superficial defect involving the complete or partial loss of the [[epidermis]] only. Because the dermis remains intact, it heals without a scar.
*   **[[Secondary Skin Lesions#Ulcer|Ulcer]]**: A deeper discontinuity in the skin surface involving the complete loss of the epidermis and extending into the dermis or deeper. It typically heals with scarring.
*   **Excoriation**: A linear scratch mark on the skin surface.
*   **Lichenification**: A patch or plaque characterized by thickened skin, hyperpigmentation, and accentuated normal skin creases. It is usually caused by repeated rubbing and scratching (the itch-scratch cycle).
*   **[[Atrophy]]**: The reduction of some or all layers of the skin.
    *   **Epidermal atrophy**: Thinning of the epidermis leading to a loss of normal skin texture and a "cigarette-paper" like wrinkling, without surface depression.
    *   **Dermal atrophy**: Loss of connective tissue in the dermis, leading to a physical depression of the lesion.
*   **[[Secondary Skin Lesions#Scar|Scar]]**: A patch or plaque where the skin surface has lost its normal contour, surface creases, and skin appendages due to abnormal reparative reactions following tissue injury.

## Specialized Skin Lesions
*   **Burrow**: A dark, serpentine, or thread-like curvilinear lesion with a minute papule at one end. It is pathognomonic and highly diagnostic of **[[scabies]]**.
*   **Comedone**: Caused by keratin plugs that form within and obstruct the pilosebaceous follicle. They can be open (blackheads) or closed (whiteheads) and are the pathognomonic hallmark of **[[acne vulgaris]]**.
*   **Erythema**: A patch of redness caused by capillary dilatation or local hyperemia.

## Vascular and Hemorrhagic Lesions
*   **Petechiae**: Tiny, non-blanching hemorrhages in the skin measuring < 1 mm in diameter.
*   **[[Hemorrhagic Disorders|Purpura]]**: Non-blanching hemorrhages in the skin measuring between 2 to 10 mm in diameter.
*   **Ecchymoses**: Large, non-blanching bruises.

> [!warning] Diagram Alert
> visual representations distinguishing various primary and secondary skin lesions including macule, papule, nodule, vesicle, bulla, scale, crust, ulcer, and lichenification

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
