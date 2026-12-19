---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Parasitic Diseases
up: 270
---

# Skin test to diagnose parasitic infections

### Intradermal Skin Tests in Parasitic Diagnosis

Intradermal skin tests are diagnostic tools utilized primarily when reliable antibody detection methods are unavailable. In modern practice, they are mostly employed for research purposes and epidemiological surveys rather than routine clinical diagnosis. 

#### Mechanism and Utility
These tests work by detecting a host's hypersensitivity reaction upon intradermal injection or topical application of specific parasitic antigens. A positive result generally indicates past or present exposure to the parasite. They are classified based on the type of immune response they elicit:
*   **Immediate hypersensitivity**: Evokes an immediate allergic response (Type I hypersensitivity).
*   **Delayed hypersensitivity**: Evokes a cell-mediated response (Type IV hypersensitivity) that typically takes 48–72 hours to develop.

> [!warning] Diagram Alert
> Flowchart demonstrating the immune pathways activated during immediate versus delayed hypersensitivity skin tests

---

### Key Skin Tests for Specific Parasitic Infections

#### 1. [[Skin test to diagnose parasitic infections|Casoni's Test]]
*   **Target Disease**: Cystic echinococcosis (Hydatid disease)
*   **Causative Agent**: *[[Echinococcus granulosus]]*
*   **Type of Reaction**: Immediate hypersensitivity reaction to hydatid fluid antigens.
*   **Antigen Used**: Sterile hydatid fluid aspirated from unilocular cysts (from dogs or humans) and sterilized by filtration.

#### 2. Montenegro Test (Also known as Leishmanin Test)
*   **Target Disease**: [[Leishmaniasis]]
*   **Causative Agent**: *Leishmania species*
*   **Type of Reaction**: Delayed hypersensitivity reaction indicating intact [[Cell Mediated Immunity]] (CMI).
*   **Clinical Significance**:
    *   *Positive Result*: Indicates prior exposure to *Leishmania antigens*. It is positive in asymptomatic individuals (making it highly useful for measuring disease burden in a community), patients with [[cutaneous leishmaniasis]], 6-8 weeks following recovery from [[visceral leishmaniasis]], and in leishmaniasis recidivans.
    *   *Negative Result*: Occurs when CMI is low, specifically in active visceral leishmaniasis and diffuse cutaneous leishmaniasis.

#### 3. Mazzotti Skin Test (Also known as DEC Patch Test)
*   **Target Disease**: [[Onchocerciasis]] 
*   **Causative Agent**: *[[Onchocerca volvulus]]*
*   **Procedure**: Involves the topical application of [[Diethylcarbamazine#Diethylcarbamazine|Diethylcarbamazine]] ([[Drugs for Filariasis|DEC]]) to the skin.
*   **Reaction**: Triggers a localized reaction characterized by erythema and pruritus (itching) resulting from the destruction of dead [[Brugia Malayi#Microfilariae|microfilariae]].
*   **Precautions**: This test should only be performed in patients with light infections and absolutely no ocular involvement, as the inflammatory response to dying worms can be severe and damaging in heavy infections.

#### 4. Bachman Intradermal Test
*   **Target Disease**: [[Trichinellosis]]
*   **Causative Agent**: *[[Trichinella spiralis]]*
*   **Utility**: An intradermal test used to detect hypersensitivity to the parasite.

---

### Summary of Parasitic Diseases Diagnosed via Skin Tests

| Skin Test / [[Antigen]] | Associated Parasitic Disease | Causative Parasite |
|---|---|---|
| **Casoni's test** | Hydatid disease | *Echinococcus granulosus* |
| **Montenegro test** | Leishmaniasis | *Leishmania species* |
| **Mazzotti skin test** | Onchocerciasis | *Onchocerca volvulus* |
| **Bachman test** | Trichinellosis | *Trichinella spiralis* |

Additionally, generic intradermal skin tests demonstrating immediate or delayed hypersensitivity have historically been described for the following conditions:
*   [[National Health Mission|Filariasis]]
*   [[Trypanosomiasis]]
*   [[Schistosomiasis]]
*   [[Toxoplasmosis]]
*   [[Ascariasis]]
*   [[Strongyloidiasis]]

*Funny & Easy Mnemonic to remember the major parasitic skin tests:*
**C**ount **M**any **M**icroscopic **B**ugs!
*   **C** = Casoni's test (Hydatid disease)
*   **M** = Montenegro test (Leishmaniasis)
*   **M** = Mazzotti skin test (Onchocerciasis)
*   **B** = Bachman test (Trichinellosis)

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
---
