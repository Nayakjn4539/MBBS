---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 936
---


*Please note that the provided sources do not contain any relevant information regarding Rosacea. Therefore, the following comprehensive notes are based on external medical knowledge; this information is not from my sources and you may want to independently verify that information.*

# Rosacea

## Definition
Rosacea is a common, chronic inflammatory skin disorder primarily affecting the central face (cheeks, nose, chin, and forehead). It is characterized by recurrent episodes of flushing, persistent erythema, telangiectasia, papules, and pustules. 

## Epidemiology
*   **Age of onset:** Typically presents in adults between 30 and 50 years of age.
*   **Demographics:** Most commonly affects individuals with fair skin (Fitzpatrick skin types I and II).
*   **Sex:** Females are affected more frequently than males, but males are more likely to develop severe fibrotic complications such as [[Rhinophyma]].

## Etiology and Pathogenesis
The exact cause is multifactorial, involving a combination of genetic predisposition, immune dysregulation, and environmental triggers.
*   **Abnormal Innate Immunity:** Increased levels of Cathelicidins (specifically the peptide LL-37) and antimicrobial peptide-processing enzymes (kallikrein 5) lead to severe localized inflammation and angiogenesis.
*   **Vascular Hyperreactivity:** Abnormal vasomotor control leads to exaggerated flushing in response to external stimuli.
*   **Microorganisms:** Overgrowth of Demodex folliculorum (a microscopic skin mite) in the hair follicles triggers local immune and inflammatory responses.
*   **UV Radiation:** Chronic sun exposure damages the dermal matrix and vascular supporting structures, promoting Telangiectasia.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of rosacea including genetic predisposition, trigger factors, elevated cathelicidins, and resulting vascular and inflammatory changes

## Clinical Subtypes
Rosacea is classically divided into four main subtypes:

| Subtype | Clinical Features |
| :--- | :--- |
| **Erythematotelangiectatic rosacea** | Persistent central facial erythema, prolonged flushing, and prominent Telangiectasia. The skin may be highly sensitive and sting or burn. |
| **Papulopustular rosacea** | Characterized by persistent erythema with transient, central facial papules or pustules. **Crucially lacks comedones**, which clinically distinguishes it from [[Acne vulgaris]]. |
| **Phymatous rosacea** | Marked by thickening of the skin with irregular surface nodularities and structural enlargement. Most commonly affects the nose (Rhinophyma), but can also affect the chin, forehead, or ears. |
| **Ocular rosacea** | Presents with a foreign body sensation, dryness, burning, itching, [[Blepharitis]], conjunctival hyperemia, and recurrent chalazia. |

### Funny Mnemonic for Rosacea Triggers
To easily remember the common triggers that exacerbate rosacea flare-ups, use the mnemonic **S-W-A-T H-E-A-T**:
*   **S**picy foods
*   **W**ind / Weather changes
*   **A**lcohol
*   **T**opical products (irritants/astringents)
*   **H**ot beverages
*   **E**xercise
*   **A**nger / Stress (emotional changes)
*   **T**emperature extremes (excessive hot or cold)

## Morphologic and Histopathologic Features
Microscopic examination of skin biopsies in Rosacea reveals several characteristic, though often non-specific, features depending on the clinical stage:
*   **Epidermis:** Generally normal or thinned, sometimes exhibiting mild spongiosis.
*   **Dermis:**
    *   A chronic perivascular and perifollicular inflammatory infiltrate consisting predominantly of [[Lymphocytes]] and [[Macrophages]].
    *   Superficial dermal edema accompanied by prominently dilated capillaries and venules (Telangiectasia).
    *   In the papulopustular stage, neutrophils may collect within the infundibulum of hair follicles, forming follicular pustules.
*   **Phymatous stage:** Exhibits marked sebaceous gland hyperplasia, follicular plugging, and extensive dermal fibrosis with increased deposition of collagen and mucin.
*   **Granulomatous Rosacea (Variant):** Shows non-caseating epithelioid granulomas surrounded by mononuclear cells in the upper and mid-dermis.
*   Presence of numerous *Demodex folliculorum* mites within the infundibula of the hair follicles is frequently observed.

## Differentiation from Acne Vulgaris
*   **Age:** Rosacea typically presents in adulthood (30+ years), while acne is most common in adolescence.
*   **Comedones:** Completely absent in rosacea; present and diagnostic in acne.
*   **Location:** Rosacea is strictly confined to the central face; acne often involves the lower face, jawline, back, chest, and shoulders.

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
