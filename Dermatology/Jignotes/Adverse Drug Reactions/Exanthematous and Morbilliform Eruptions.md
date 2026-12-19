---
status: pending
tags: []
subject: Dermatology
topic: Adverse Drug Reactions
up: 142
---

# Exanthematous and Morbilliform Eruptions

### Exanthematous and Morbilliform Drug Eruptions

Exanthematous drug eruptions (also known as maculopapular drug eruptions) are the most frequently encountered cutaneous manifestations of adverse drug reactions. They are characterized by a generalized, symmetrical distribution of erythematous macules and papules and are often colloquially referred to as morbilliform eruptions (measles-like).

#### Pathogenesis
*   **Mechanism:** These eruptions are a classic manifestation of a [[Type IV hypersensitivity]] (cell-mediated) immunologic reaction. 
*   Sensitized T-cells react with the drug or its metabolites presented by antigen-presenting cells in the skin, leading to a localized inflammatory response.

#### Clinical Features
*   **Onset (Latent Period):** Typically develops **1 to 3 weeks** after the initiation of the offending medication. In previously sensitized individuals, the eruption may occur much faster, sometimes within 3 days.
*   **Morphology:**
    *   Begins as erythematous macules that evolve into palpable papules.
    *   **Centrifugal Spread:** Lesions frequently begin on the trunk and spread symmetrically and centrifugally to the extremities.
    *   The lesions often coalesce to form large polycyclic or polygyrate plaques.
*   **Symptoms:** 
    *   **Always itchy**; pruritus is a hallmark feature.
    *   Mild pyrexia (low-grade fever) may be present, though this is sometimes attributable to the underlying illness being treated.
*   **Resolution:** The rash typically subsides within **1 to 2 weeks** after discontinuing the offending drug, often followed by mild desquamation (peeling) and occasionally dusky-brown post-inflammatory hyperpigmentation.

> [!warning] Diagram Alert
> Clinical photograph or medical illustration showing a generalized, symmetrical, erythematous maculopapular/morbilliform rash spreading centrifugally from the trunk to the extremities.

#### Clinical Patterns of Exanthematous Eruptions
Exanthems can present in several distinct morphological patterns:

| Pattern | Clinical Appearance |
| :--- | :--- |
| **Morbilliform** | Measles-like; isolated and coalescing erythematous macules and papules. |
| **Scarlatiniform** | Scarlet fever-like; punctate, pin-head sized lesions with a tendency to coalesce, often accompanied by scaling. |
| **Rubelliform** | Isolated, lentil-sized macules and papules resembling Rubella. |
| **Papulosquamous** | Scaly papules and plaques mimicking conditions like psoriasis. |
| **Reticular / Sheet-like** | Diffuse erythema with extensive scaling or net-like patterns. |

#### Common Offending Drugs
A wide variety of medications can trigger these eruptions. 

**Mnemonic to remember common culprits:** **PANS**
*   **P**enicillins and other antibiotics (Ampicillin, Amoxicillin, Cephalosporins, Streptomycin)
*   **A**llopurinol (uricosuric agents)
*   **N**SAIDs (Acetylsalicylic acid, Ibuprofen, Phenylbutazone, Diclofenac)
*   **S**ulfa drugs & **S**eizure medications (Sulfamethoxazole, Barbiturates, Phenytoin, Carbamazepine, Lamotrigine)

*Other agents:* Antidiabetics (Tolbutamide, Chlorpropamide), Cytostatic agents (Bleomycin), and Antiretrovirals (Nevirapine).

#### Diagnosis and Evaluation
The diagnosis of a cutaneous drug reaction is primarily clinical.
1.  **Temporal Relationship:** Establish a clear timeline between the administration of the drug and the onset of symptoms.
2.  **Medication History:** Thoroughly review all prescription drugs, over-the-counter medications, and supplements.
3.  **Clinical Course:** Withdrawal of the suspected drug should be followed by the disappearance of the lesions.
4.  **Testing:** Patch testing and intradermal testing for the confirmation of the incriminated drug in morbilliform exanthems are not standardized and are rarely helpful on their own.

#### Differential Diagnosis
Such eruptions pose a diagnostic dilemma as they closely mimic [[viral exanthems]]. 

| Feature | Drug Eruptions | Viral Exanthems |
| :--- | :--- | :--- |
| **Etiology** | Drug exposure (1-3 weeks prior) | [[Rubella]], [[Measles\|Rubeola]], [[Infectious mononucleosis]], Echovirus, Coxsackievirus |
| **Pruritus** | Very common, often severe | Less common or milder |
| **Systemic Symptoms** | Mild fever, eosinophilia | Prominent prodrome (high fever, coryza, cough, conjunctivitis, lymphadenopathy) |
| **Resolution** | Fades upon drug withdrawal | Self-limiting based on viral course |

#### Warning Signs of Severe Reactions
While simple exanthems are benign, they can sometimes represent the early stages of a complex and life-threatening reaction such as [[Drug Reaction with Eosinophilia and Systemic Symptoms]] (DRESS syndrome) or [[Toxic Epidermal Necrolysis]]. 

**Red Flags indicating a need for immediate intervention:**
*   High [[Pulmonary Eosinophilia|eosinophilia]] in peripheral blood.
*   Prominent lymphadenopathy or organomegaly.
*   Mucosal involvement or skin tenderness/blistering.

#### Management
1.  **Discontinuation:** The primary intervention is to stop the offending medication immediately. 
2.  **Supportive Care:** Provide symptomatic relief for pruritus.
    *   Topical therapies: Corticosteroids and antipruritics.
    *   Systemic therapies: Oral antihistamines. 
3.  **Continuation in specific scenarios:** Occasionally, if the drug is life-saving and irreplaceable, the eruption may clear even if the drug is continued, though this must be managed with extreme caution.
4.  **Rechallenge:** Re-administering the drug usually results in the reappearance of the eruption. However, in certain settings like [[HIV  AIDS|HIV infection]] with mild reactions to trimethoprim-sulfamethoxazole, careful dose-escalation re-exposure may be tolerated.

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
