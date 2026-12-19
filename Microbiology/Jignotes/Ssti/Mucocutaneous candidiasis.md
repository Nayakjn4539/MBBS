---
status: pending
tags: []
subject: Microbiology
topic: Ssti
up: 591
---

### Mucocutaneous Candidiasis

Mucocutaneous candidiasis is an opportunistic fungal infection affecting the skin and mucous membranes. It is primarily caused by the yeast-like fungus **[[Candida albicans]]**, which is a part of the normal human flora found in the skin, mouth, vagina, and intestines. 

#### Etiology
While **Candida albicans** is the most common and pathogenic species, several other non-albicans species can also cause infection.
*   *Candida albicans* (most common)
*   *Candida tropicalis*
*   *Candida glabrata* (Note: does not produce pseudohyphae)
*   *Candida krusei*
*   *Candida parapsilosis*
*   *Candida dubliniensis*

#### Pathogenesis and Virulence Factors
Infection typically occurs when competing bacterial flora are eliminated (e.g., by broad-spectrum antibiotics) or when the host's immune system is compromised, allowing the yeast to overgrow. 
*   **Adhesins**: Facilitate attachment to the epithelial surfaces of the skin and mucosa.
*   **Enzymes**: Aspartyl proteinases and serine proteinases aid in tissue invasion.
*   **Toxins**: Glycoprotein extracts from the Candida cell wall possess pyrogenic properties similar to bacterial endotoxins.
*   **Pseudohyphae**: The presence of pseudohyphae indicates an active infection, and phospholipase released from the hyphal tips assists in tissue invasion.

#### Risk Factors
Various host factors predispose individuals to [[candidiasis]].
*   **Mnemonic:** **"ABCD"** 
    *   **A**ntibiotics (broad-spectrum suppress normal flora)
    *   **B**abies and Elderly (extremes of age)
    *   **C**orticosteroids and Cellular immunodeficiency (HIV/AIDS, post-transplantation, malignancy)
    *   **D**iabetes mellitus, Diet (zinc/iron deficiency), and Delivery (pregnancy)

#### Clinical Manifestations
Mucocutaneous candidiasis presents in various forms depending on the anatomical site involved.

**1. Mucosal Candidiasis**
*   **[[Candidiasis-Oral|Oral candidiasis]] (Oral thrush)**: Presents as raised, creamy white, adherent, painless patches on the oral mucosa, tongue, or gums. Plaques can become confluent, ulcerate, and spread to the throat.
*   **Esophageal candidiasis**: Often an extension of oral thrush and is considered a hallmark indicator of full-blown [[Acquired Immunodeficiency Syndrome]] (AIDS).
*   **Vulvovaginal candidiasis**: Characterized by severe pruritus, burning pain of the vulva and vagina, and a thick, whitish, curd-like vaginal discharge.
*   **Balanitis and Balanoposthitis**: Occurs primarily in uncircumcised males.
*   **Angular stomatitis**: Fissuring and inflammation at the corners of the mouth.

**2. Cutaneous Candidiasis**
*   **[[Intertrigo]]**: Erythema and maceration in moist skin folds (axilla, groin, inframammary regions).
*   **Diaper dermatitis**: Common "napkin rash" in infants.
*   **Paronychia**: Infection and inflammation of the nail folds.
*   **[[Onychomycosis]]**: Infection of the nail bed.

**3. Chronic Mucocutaneous Candidiasis**
*   A rare condition seen in infants and children with a profound defect in cell-mediated immunity (T-cell defect).
*   Leads to severe, refractory superficial infections of the skin, mucous membranes, hair, and nails.
*   Often associated with underlying endocrine abnormalities and autoimmune disorders.

**4. Allergic Candidiasis**
*   **Candidid reaction ("Id" reaction)**: An allergic response to the metabolites of Candida, presenting as vesicular lesions commonly in the web spaces of the hands.

> [!warning] Diagram Alert
> Flowchart illustrating the progression from superficial oral candidiasis to esophageal candidiasis in an immunocompromised patient, highlighting characteristic white plaques

#### Laboratory Diagnosis

| Diagnostic Method | Finding / Characteristic |
| :--- | :--- |
| **Specimen Collection** | Mucosal swabs, skin scrapings, nail clippings, or tissue biopsies depending on the lesion site. |
| **Direct Microscopy** | Gram stain or wet mount (with 10% [[KOH Mount\|Potassium hydroxide]]) reveals gram-positive, oval, budding yeast cells (4–6 µm) with pseudohyphae. *Note: Candida glabrata does not form pseudohyphae*. |
| **Culture** | Readily grows on Sabouraud dextrose agar (SDA) with antibiotics at 37°C. Produces creamy white, smooth, pasty colonies with a characteristic yeasty odor. Can also grow on standard blood agar. |
| **Germ Tube Test** | Also known as the Reynolds-Braude phenomenon; positive for *Candida albicans* and *Candida dubliniensis*. |
| **Corn Meal Agar** | Identifies specific species based on the formation of thick-walled round spores called chlamydospores (typical of *C. albicans*). |
| **Chrom Agar** | Differentiates *Candida* species based on the production of specific colored pigments. |

#### Treatment

The choice of antifungal therapy depends on the severity and site of the infection.

*   **Oral Thrush and Cutaneous Candidiasis**: Treated effectively with topical azoles such as [[clotrimazole]] or polyenes like [[nystatin]].
*   **Vulvovaginal and Esophageal Candidiasis**: Oral [[fluconazole]] is the drug of choice.
*   **Chronic Mucocutaneous Candidiasis**: May require transfer factor therapy combined with [[amphotericin B]].
*   **Drug Resistance Considerations**: *Candida glabrata* and *Candida krusei* exhibit intrinsic resistance to standard azoles and are refractory to azole therapy; alternative agents like amphotericin B or echinocandins (e.g., [[caspofungin]], [[micafungin]]) must be used.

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
