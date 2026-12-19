---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 64
---

# Verruga Peruana

#### Etiology and Transmission

- **Pathogen:** `Verruga peruana is caused by `Bartonella bacilliformis.
- **Microbiological Characteristics:** `Bartonella bacilliformis` is an aerobic bacillus that is fastidious and structurally a `gram-negative bacillus.
- **Vector:** The disease is transmitted to humans via `arthropod vectors, specifically through the bite of the `sandfly.

#### Clinical Features

`Bartonella bacilliformis` infection typically manifests in two distinct phases or presentations:

1.  **Systemic Phase:** Known as [[Oroya fever]], this is the acute, life-threatening febrile stage of the illness.
2.  **Cutaneous Phase:** Known as `Verruga peruana`, this represents the chronic, eruptive phase.
    - _Morphology:_ The unique characteristic of [[Bartonella Henselae|Bartonella]] infections is their ability to induce vascular proliferation. The skin lesions of `Verruga peruana` clinically and histologically mirror those seen in bacillary angiomatosis.

> [!warning] Diagram Alert
> Flowchart illustrating the biphasic disease progression of Bartonella bacilliformis infection, starting from sandfly inoculation, leading to acute Oroya fever, and followed by the chronic vascular proliferation of Verruga peruana

#### Diagnosis and Histopathology

The diagnosis relies heavily on tissue identification since Bartonella species are notoriously difficult to culture.

- **Skin Biopsy:** A biopsy of the cutaneous lesion will show `vascular proliferation` bearing the same histological features as `bacillary angiomatosis`.
- **Staining Characteristics:**
  - **Gram Stain:** The bacilli stain very poorly on routine `tissue Gram staining and this method is unreliable.
  - **Silver Stains:** Modified silver stains, particularly the Warthin-Starry stain, are classically used to identify these organisms in affected tissue.
  - **Giemsa Stain:** Giemsa staining is highly effective for visualizing the organisms within the skin biopsy. Additionally, in patients presenting with `Oroya fever`, the `Giemsa stain is diagnostic when it demonstrates the bacteria either attached to or inside circulating [[Red Cells|erythrocytes]].
- **Advanced Diagnostics:** In cases where routine histochemical staining is negative or ambiguous, `electron microscopy or [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR) can be utilized to confirm the presence of the pathogen.

| Diagnostic Modality           | Utility in _Bartonella bacilliformis_ Infection                                         |
| :---------------------------- | :-------------------------------------------------------------------------------------- |
| **Culture**                   | Poor yield; the bacteria are extremely fastidious and difficult to grow.                |
| **Gram Stain**                | Low sensitivity; organisms stain poorly in tissue.                                      |
| **Warthin-Starry Stain**      | High utility; classical modified silver stain used to identify the bacilli in tissue.   |
| **Giemsa Stain**              | High utility; demonstrates bacteria in skin biopsies and circulating erythrocytes.      |
| **PCR / Electron Microscopy** | Reserved for cases with negative routine stains to identify characteristic bacilli/DNA. |

> **Mnemonic for Bartonella Stains:**
> **W**e **G**ot **B**ugs!
> **W**arthin-Starry and **G**iemsa stains are used to identify **B**artonella.

#### Management and Prevention

- **Pharmacotherapy:** The antibiotic treatment of choice is [[chloramphenicol]] administered at a dose of 2 g/day.
- **Clinical Rationale:** `Chloramphenicol` is particularly essential because patients with `Oroya fever` are highly susceptible to Salmonella coinfection, which represents the most frequent cause of mortality in these individuals.
- **Prophylaxis:** Prevention focuses entirely on vector control and rigorous protection against `sandfly bites.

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
