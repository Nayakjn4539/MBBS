---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 558
---

# Congenital Erythropoietic Porphyria

### Congenital Erythropoietic Porphyria (CEP)

**Synonyms:** Gunther's disease

Congenital Erythropoietic Porphyria is a rare, inherited metabolic disorder of heme biosynthesis. Unlike most other porphyrias which are inherited in an autosomal dominant pattern, CEP is unique in its inheritance and specific clinical presentation.

#### Basic Characteristics
*   **Inheritance Pattern:** [[Autosomal recessive]] trait.
*   **Affected Tissue:** Erythropoietic tissues (primarily the bone marrow).
*   **Defective Enzyme:** Uroporphyrinogen III synthase (also known as Uroporphyrinogen III cosynthase).

> [!warning] Diagram Alert
> Flowchart showing the heme biosynthesis pathway, highlighting the blockade at Uroporphyrinogen III synthase and the subsequent spontaneous conversion of hydroxymethylbilane to Uroporphyrinogen I and Coproporphyrin I

---

#### Biochemical Pathogenesis

*   **Normal Pathway:** The enzyme Uroporphyrinogen III synthase converts Hydroxymethylbilane (a linear tetrapyrrole) into Uroporphyrinogen III (the functional type III isomer needed for [[heme synthesis]]).
*   **Defective Pathway:** Due to the enzyme deficiency, Hydroxymethylbilane accumulates and spontaneously cyclizes to form **Type I isomers** instead of Type III.
*   **Accumulated Metabolites:** Massive quantities of Uroporphyrinogen I and Coproporphyrinogen I are formed. These are oxidized into their respective red pigments:
    *   Uroporphyrin I 
    *   Coproporphyrin I
*   **Consequence:** These useless Type I porphyrins accumulate heavily in the bone marrow, [[Red Cells|erythrocytes]], plasma, urine, and feces. The relative lack of adequate heme production can also cause a derepression of [[ALA synthase]], further worsening the overproduction of intermediates.

---

#### Clinical Features

Symptoms typically present very early, either *in utero* or shortly after birth.

*   **Dermatological:** 
    *   Severe, disfiguring cutaneous photosensitivity. 
    *   Exposure to visible light causes itching, burning, blistering, and severe scarring/mutilation of sun-exposed skin (ears, nose, hands).
    *   *Clinical Trivia:* The severe disfigurement and avoidance of sunlight have suggested victims of CEP as the historical prototypes for "werewolves."
*   **Dental:** 
    *   Erythrodontia: Porphyrins deposit in the teeth, causing a brownish or reddish discoloration.
    *   The teeth display a brilliant red fluorescence when illuminated with long [[Radiation Carcinogenesis|ultraviolet light]] (Wood's lamp).
*   **Hematological:** 
    *   Accumulated porphyrins damage red blood cells, leading to increased hemolysis and hemolytic anemia.
    *   Compensatory splenomegaly (enlarged spleen) due to the destruction of damaged erythrocytes.
*   **Systemic/Pediatric:** 
    *   Can present *in utero* as non-immune hydrops fetalis.
    *   Infants present with pink stains in diapers or **port-wine colored urine** due to excreted porphyrins.

---

#### Diagnosis

| Diagnostic Marker | Finding in CEP |
| :--- | :--- |
| **Urine** | Markedly elevated Uroporphyrin I and Coproporphyrin I; presents as port-wine/red colored urine. |
| **Feces** | Markedly elevated Coproporphyrin I (predominant porphyrin in feces). |
| **Erythrocytes** | Exhibit distinct red fluorescence under microscopy; elevated Uroporphyrin I. |
| **Prenatal Screening** | Porphyrins detected in [[amniotic fluid]]; decreased UROS enzyme activity in chorionic villus or cultured amniotic cells. |

---

#### Treatment and Management

*   **Sunlight Protection:** Absolute avoidance of sunlight, use of protective clothing, and barrier sunscreens. 
*   **Medical Therapy:** Oral administration of Beta-carotene is highly recommended. It acts as a free radical scavenger and improves tolerance to sunlight, decreasing photosensitivity.
*   **Symptomatic Support:** Management of hemolytic anemia (which may require transfusions or, in severe cases, splenectomy to reduce erythrocyte destruction).
*   **Advanced Therapies:** Bone marrow transplantation (since the defect originates in erythropoietic cells) and experimental [[Gene therapy and application of genetics in medicine|Gene therapy]] using human cDNA UROS retroviral vectors.

---

**Mnemonic to Remember CEP (Gunther's Disease):**
**"Werewolves LOVE the Dark"**
*   **L**ight causes blistering (Photosensitivity)
*   **O**nly Recessive (Inherited as Autosomal recessive)
*   **V**ampire/Werewolf teeth (Erythrodontia - red/pink fluorescent teeth)
*   **E**rythropoietic Porphyria (Defect in Uroporphyrinogen III synthase)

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
