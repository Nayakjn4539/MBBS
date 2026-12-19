---
status: pending
tags: []
subject: Pathology
topic: Oral Cavity
up: 550
---

# Gingivitis

**Definition and Overview**
Gingivitis is the inflammation of the gingiva (the gums surrounding the teeth). It represents the earliest and most common stage of inflammatory periodontal disease, typically presenting initially as chronic marginal gingivitis. 

**Etiology and Predisposing Factors**
The development of gingivitis and subsequent periodontal disease is multifactorial, driven by a combination of local oral conditions and systemic host factors.

*Local Oral Factors:*
*   **Bacterial plaque**: The primary instigator, forming a biofilm around the teeth.
*   **Calculus** (commonly known as **tartar**): Calcified plaque adhered to the tooth surface.
*   **Impacted food**: Accumulation of food debris between teeth promotes bacterial growth.
*   **Tooth decay** (dental caries): Acts as a retentive area for bacteria.
*   **Ill-fitting dental appliances**: Causes mechanical irritation and localized plaque retention.

*Systemic and Host Factors:*
*   **Hormonal shifts**: There is an increased incidence during pregnancy and puberty.
*   **Pharmacological agents**: The use of drugs like dilantin (phenytoin) is strongly associated with gingival inflammation and overgrowth.
*   **Metabolic disorders**: Uncontrolled [[diabetes mellitus]] significantly increases susceptibility to gingival infections.

**Pathogenesis**
The disease process is initiated at the anatomic junction of the tooth and the gum:
1.  The **gingival sulcus** provides a convenient anatomical pocket for the lodgement of food debris.
2.  This stagnation facilitates the rapid accumulation and proliferation of microorganisms, leading to the formation of adherent **bacterial plaque**.
3.  The chronic presence of these bacterial antigens and local irritants (like calculus) incites a localized inflammatory response.
4.  This manifests clinically and pathologically as **chronic marginal gingivitis**. If left untreated, the chronic inflammation and degeneration of the supporting tissues can progress to tooth loss.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of gingivitis from the lodgement of food debris in the gingival sulcus to the formation of bacterial plaque and development of chronic marginal gingivitis

**Associated Gingival Lesions**
Apart from simple inflammation, the gingiva can undergo other pathologic and proliferative changes in response to irritation or unknown factors:
*   **Fibrous epulis**: A localized, tumor-like hyperplasia of the connective tissue on the gingiva. It develops as a reactive, non-neoplastic lesion following local trauma or chronic inflammation in the area.
*   **Fibromatosis gingivae**: A widespread, diffuse fibrous overgrowth of the entire gingiva of unknown etiology. In severe presentations, the hyperplastic fibrous tissue may completely cover the teeth.

**Summary of Causes**

| Category | Specific Factors |
| :--- | :--- |
| **Local Irritants** | Bacterial plaques, calculus (tartar) |
| **Dental Factors** | Tooth decay, ill-fitting dental appliances, impacted food |
| **Systemic/Endocrine** | Pregnancy, puberty, uncontrolled diabetes mellitus |
| **Pharmacological** | Dilantin |

*(Note: Detailed clinical staging, specific immunological mechanisms, and non-plaque-induced viral/fungal forms of gingivitis are not explicitly covered in the provided sources. Please independently verify these aspects if required for advanced clinical study.)*

**Mnemonic**
To easily remember the causes and predisposing factors for gingivitis, just remember why **GUM BLEEDS**:
*   **G**ingival sulcus (acts as a site for debris lodgement)
*   **U**ncontrolled diabetes mellitus
*   **M**edications (like dilantin)
*   **B**acterial plaque (primary cause)
*   **L**ocal irritation (ill-fitting dental appliances)
*   **E**ndocrine changes (Puberty)
*   **E**xpectant mothers (Pregnancy)
*   **D**ecay (tooth decay)
*   **S**tones (calculus / tartar)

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
