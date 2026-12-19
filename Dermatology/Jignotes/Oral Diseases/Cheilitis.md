---
status: pending
tags: []
subject: Dermatology
topic: Oral Diseases
up: 309
---

# Cheilitis

Cheilitis refers to an inflammatory condition of the lips that presents in several distinct morphological and etiological variants. 

#### 1. Exfoliative Cheilitis (Cheilitis Exfoliativa)
A primarily desquamative, mildly inflammatory condition of the lips. 

*   **Etiology**: The exact cause is unknown, but it can also manifest as a secondary reaction to other underlying disease states. 
*   **Clinical Features**: 
    *   Presents as a persistently recurring lesion characterized by scaling and sometimes crusting.
    *   Most frequently affects the upper lip.
    *   The recurrent exfoliation leaves behind a temporarily erythematous and tender surface.
*   **Management**: Use of petrolatum or zinc oxide ointment is recommended to soothe and heal fissures.

#### 2. Cheilitis Glandularis
A rare chronic inflammatory disorder of the labial salivary glands. 
*   **Clinical Relevance**: It presents with swelling and enlargement of the lips and is a key differential diagnosis for Cheilitis granulomatosa and other causes of lip enlargement (such as solid edema, [[angioedema]], and [[sarcoidosis]]).

#### 3. Angular Cheilitis (Perlèche)
An intertriginous dermatitis affecting the angles of the mouth.

> [!warning] Diagram Alert
> Illustration of the mouth highlighting fissures and erythema radiating downward and outward from the labial commissures, characteristic of Angular Cheilitis

**Etiology and Predisposing Factors**
It is caused by excessive wetness or dryness of the labial commissures and is frequently complicated by secondary infections. Key predisposing factors include:
*   **Anatomical & Age-Related Changes**: Highly prevalent in elderly individuals who wear dentures. Overhanging of the upper lip and cheek, combined with the recession and atrophy of alveolar ridges, leads to a decreased vertical facial dimension.
*   **Nutritional Deficiencies**: Strongly associated with Riboflavin deficiency (Vitamin B2 deficiency), which presents with angular stomatitis and magenta tongue, as well as [[iron deficiency anemia]].
*   **Behavioral Factors**: Lip licking and excessive salivation.
*   **Infectious Agents**: Secondary colonization and infection by [[Candida albicans]] or [[Staphylococcus aureus]].

**Clinical Features**
*   Fissures that radiate downward and outward from the labial commissures.
*   Soreness, erythema, and sometimes white plaques at the angles of the mouth.
*   The intertrigo may extend outward to involve the folds of the facial skin.
*   May also manifest as an associated sign in 10% of patients with eruptive lingual papillitis or as part of allergic contact cheilitis.

**Management of Angular Cheilitis**
Treatment requires a multi-modal approach addressing the underlying anatomical, infectious, or nutritional causes:

| Treatment Modality | Specific Interventions |
| :--- | :--- |
| **Anatomical Correction** | "Opening the bite" by improving denture fit, capping teeth, replacing lost teeth, or increasing denture height to restore vertical facial dimension. |
| **Topical Antimicrobials** | • **Mixed/Candidal**: Topical [[nystatin]] combined with iodochlorhydroxyquin in a hydrocortisone ointment. <br> • **Stubborn Cases**: A stronger corticosteroid (e.g., desonide) with an anticandidal agent. <br> • **Bacterial**: Mupirocin ointment if *Staphylococcus aureus* is confirmed. |
| **Cosmetic & Surgical** | • Injection of [[Alveolar-Capillary Membrane\|collagen]] or insertion of Softform implants to obliterate deep angular creases. <br> • Excision of the region followed by a rotating flap graft (reserved for highly resistant cases). |
| **Systemic/Nutritional** | Maximize therapy for underlying diseases and correct any underlying vitamin deficiencies or [[Definition and Classification of Anemia\|anemia]]. |

> **Mnemonic for Angular Cheilitis Triggers: WENDY**
> **W**etness / Weather (excessive dryness)
> **E**lderly (decreased vertical facial dimension)
> **N**utritional deficiencies (Riboflavin, Iron)
> **D**entures (poorly fitting)
> **Y**east (*Candida albicans*) / *S. aureus*

#### 4. Other Notable Forms of Cheilitis

*   **Allergic Contact Cheilitis**: Most common on the vermilion border. Over 90% of cases occur in women, heavily linked to lipsticks (over 50%), dental preparations, sunscreens, and foods like mangoes. Presents with dryness, fissuring, crusting, and angular cheilitis.
*   **Plasma Cell Cheilitis**: A sharply outlined, infiltrated, dark red plaque with lacquer-like glazing. Histology shows band-like plasma cell infiltration. Responds well to topical tacrolimus ointment or clobetasol propionate ointment.
*   **Cheilitis Granulomatosa**: Sudden, progressive swelling of the lips (usually the upper lip first) without ulceration or scaling. Characterized by tuberculoid granulomas. It can be part of Melkersson-Rosenthal syndrome or an early sign of [[Crohn's disease]] or sarcoidosis.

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
