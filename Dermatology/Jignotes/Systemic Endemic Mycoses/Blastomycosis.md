---
status: pending
tags: []
subject: Dermatology
topic: Systemic Endemic Mycoses
up: 141
---

# Blastomycosis

## Etiology and Pathology
Blastomycosis, also historically referred to as Gilchrist's disease (described in 1894), is an infectious disease caused by [[Blastomycosis|Blastomyces dermatitidis]]. This pathogen is a dimorphic fungus that exists as a soil saprophyte and is frequently found in soil and various animal habitats. 

The organism exhibits thermal dimorphism:
*   **Mycelial phase:** Occurs at room temperature.
*   **Yeast phase:** Occurs at 37°C (human body temperature).

## Pathogenesis and Clinical Presentation
Like most deep mycoses, cutaneous manifestations of blastomycosis are typically evidence of a disseminated systemic infection that originates from a primary pulmonary focus following the inhalation of aerosolized fungal spores. 

**Cutaneous Features:**
*   Skin lesions frequently present with a sharply delineated advancing border and central atrophic healing.
*   Lesions may clinically masquerade as [[Adnexal Tumours|pyoderma gangrenosum]].
*   The lesions often contain purulent exudates which are highly useful for diagnostic sampling.

> [!warning] Diagram Alert
> clinical presentation of cutaneous blastomycosis showing verrucous plaques with advancing borders and central atrophic healing

## Mycology and Diagnostic Investigations
Because clinical diagnosis can mimic several other granulomatous or ulcerative diseases, laboratory confirmation is essential. 

**Direct Microscopic Examination:**
*   A potassium hydroxide slide (KOH preparation) of the purulent exudates obtained from skin lesions should always be performed.
*   Tissue examination reveals single budding cells and spherules.

**Fungal Culture:**
Culturing the fungus can be challenging and should be performed by a qualified laboratory. 
*   **Media utilized:** Sabouraud dextrose agar, Mycosel agar, and brain-heart infusion agar enriched with blood.
*   **Room temperature growth (Mycelial phase):** Forms a white, cottony aerial mycelium in 10 to 14 days that turns tan as it ages. Microscopic evaluation of the mold shows septate mycelia with characteristic round to oval conidia (3–5 µm) attached to the sides of the hyphae.
*   **37°C growth (Yeast phase):** Develops into a slow-growing, wrinkled yeast colony showing single budding cells, spherules, and occasionally abortive hyphae.

**Adjunctive Testing:**
*   A DNA probe detection assay is available for rapid confirmation of the cultured organism.
*   Serologic testing may also assist in establishing the diagnosis.

## Differential Diagnosis
Blastomycosis can be a great mimicker of other dermatologic and infectious conditions. The diagnosis must be carefully distinguished from the following entities:

| Disease Category | Specific Conditions to Differentiate |
| :--- | :--- |
| **Infectious Diseases** | [[Tuberculosis verrucosa cutis]], [[syphilis]], [[granuloma inguinale]], blastomycosis-like pyoderma, trichophytic granuloma |
| **Autoimmune/Inflammatory** | [[Pemphigus vegetans]] |
| **Reactions/Toxins** | Halogenoderma (bromide and iodide eruptions), drug eruptions |

*Clinical Pearl:* The clinical course of blastomycosis is generally more rapid and produces more extensive involvement compared to the slow progression of tuberculosis verrucosa cutis. Furthermore, while halogenoderma can be clinically indistinguishable from blastomycosis, it is usually more acutely inflammatory; a thorough drug history and blood/urine tests help rule it out.

## Variant: South American Blastomycosis 
It is important to differentiate North American blastomycosis from South American blastomycosis (also known as [[paracoccidioidomycosis]]). 
*   **Pathogen:** [[Paracoccidioides brasiliensis]].
*   **Clinical Presentation:** Primarily involves mucocutaneous tissues starting in the mouth (small papules and ulcerations of the gingiva, tongue, and lips) that can cause extensive destruction of the nose and face. It may also have a lymphangitic or visceral presentation.
*   **Histopathology:** Shows large round cells (10–60 µm) with multiple buds resembling a "mariner’s wheel".
*   **Treatment:** Generally treated with trimethoprim-sulfamethoxazole, or [[amphotericin B]] for severe or refractory cases.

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
