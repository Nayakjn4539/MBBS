---
status: pending
tags: []
subject: Dermatology
topic: Vesiculobullous Disorders
up: 40
---

# Bullous Pemphigoid

Bullous pemphigoid (BP) is a chronic, autoimmune subepidermal blistering disorder predominantly affecting the elderly population (typically in their 6th to 8th decades of life). It is characterized by the formation of large, tense, and itchy bullae over normal or erythematous skin.

#### Etiology and Pathogenesis
The underlying mechanism involves an autoimmune attack against components of the basement membrane zone (BMZ) that anchor the epidermis to the dermis.
*   **Target Antigens:** The autoantibodies (primarily [[IgG]]) target structural proteins of the hemidesmosomes.
    *   **BPAG-1** (BP230): A 230 kDa intracellular plaque protein.
    *   **BPAG-2** (BP180): A 180 kDa transmembrane protein containing type XVII collagen.
*   **Mechanism of Blistering:** Antigen-antibody binding triggers complement activation, massive eosinophil recruitment, and the release of proteolytic enzymes. This enzymatic destruction breaks the BMZ at the level of the lamina lucida, resulting in a subepidermal split.
*   **Acantholysis:** Notably absent, as the desmosomes connecting the keratinocytes remain intact.

> [!warning] Diagram Alert
> illustration showing the dermoepidermal junction with hemidesmosomes, identifying BPAG1 and BPAG2 as autoantibody targets, and highlighting the subepidermal split at the lamina lucida

#### Clinical Features
*   **Primary Lesions:** Patients present with intensely itchy, tense bullae that may contain clear serous or hemorrhagic fluid. 
*   **Base:** The blisters arise on normal skin or over an erythematous, urticarial base.
*   **Rupture and Healing:** Unlike in pemphigus, the bullae are tough and rupture less readily. When they do collapse, the thick roof simply settles down. They heal without extension, often leaving behind [[milia]] (small white keratin cysts).
*   **Distribution:** Favor the flexures, lower abdomen, trunk, and proximal extremities.
*   **Mucosal Involvement:** Rare or infrequent (seen in only 10-20% of patients), which is a key differentiating feature from [[pemphigus vulgaris]].
*   **Clinical Signs:**
    *   **Nikolsky sign:** Negative (application of lateral pressure on unblistered skin does not induce epidermal shedding).
    *   **Bulla spread sign:** Unidirectional pressure over the top of the bulla leads to extension of the blister with round, regular margins.
    *   **Asboe-Hansen sign:** Positive (vertical pressure on the intact blister causes it to spread to adjacent unblistered skin).

#### Clinical Variants
While the classical presentation involves tense bullae, BP can present atypically:
*   **Pemphigoid nodularis:** Resembles prurigo nodularis.
*   **Pemphigoid vegetans:** Vegetative plaques similar to pemphigus vegetans but with a subepidermal split.
*   **Erythrodermic pemphigoid:** Presenting with generalized erythroderma.
*   **Nonbullous variant:** Presents merely as generalized pruritus, pruritic eczema, or urticarial eruptions accompanied by peripheral eosinophilia.

#### Investigations
*   **[[Tzanck Smear]]:** Cytodiagnostic evaluation of blister fluid reveals numerous [[Neutrophil Structure and Function|eosinophils]]; acantholytic cells are completely absent.
*   **Histopathology:** Skin biopsy of an intact blister shows a subepidermal bulla situated at the lamina lucida. The inflammatory infiltrate in the dermis and within the blister cavity is rich in eosinophils mixed with some [[Leukocyte Classification#Neutrophils|neutrophils]]. 
*   **Direct Immunofluorescence (DIF):** The *investigation of choice*. It demonstrates a continuous, linear deposition of IgG and C3 along the dermoepidermal junction (DEJ).
*   **Indirect Immunofluorescence (IIF):** Detects circulating IgG anti-BMZ antibodies in the serum of approximately 70-90% of affected patients.

#### Differential Diagnosis: Bullous Pemphigoid vs. Pemphigus Vulgaris

| Feature | Bullous Pemphigoid | Pemphigus Vulgaris |
| :--- | :--- | :--- |
| **Age of Onset** | Elderly (60-80 years) | Younger to middle age (40-60 years) |
| **Morphology** | Tense, thick-walled bullae; often hemorrhagic | Flaccid, thin-walled bullae; rupture easily |
| **Mucosal Lesions** | Infrequent (10-20%) | Almost always present (90-95%) |
| **Nikolsky Sign** | Negative | Positive |
| **Location of Split** | Subepidermal (Lamina lucida) | Intraepidermal (Suprabasal) |
| **Tzanck Smear** | Eosinophils; no acantholysis | Acantholytic cells present |
| **Direct Immunofluorescence** | Linear IgG and C3 at the DEJ | Intercellular "fish-net" pattern of IgG |

> **Mnemonic to remember Bullous Pemphigoid:** 
> **BP** = **B**elow **P**idermis (Subepidermal split)
> **BP** = **B**ig **P**roteins targeted (BPAG1/BPAG2 at the basement membrane)
> **BP** = **B**ulging **P**ockets (Tense bullae that do not rupture easily)
> **BP** = **B**ad **P**ruritus (Intensely itchy with eosinophils)

#### Management
Treatment aims to suppress the autoimmune response and control inflammation. The choice of therapy depends on disease severity:
*   **Localized or Mild Disease:** 
    *   Potent Corticosteroids.
    *   [[Dapsone]].
    *   Combination of [[tetracyclines]] and niacinamide (nicotinamide).
*   **Generalized or Severe Disease:**
    *   **Systemic corticosteroids:** [[Prednisolone]] in moderate to high doses. Once remission is achieved, the dose is gradually tapered.
    *   **Immunosuppressive adjuvants:** Used as steroid-sparing agents. Options include [[azathioprine]], [[methotrexate]], or [[mycophenolate mofetil]].
    *   **Biologics:** [[Rituximab]] or intravenous immune globulin (IVIG) may be considered in refractory cases.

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
