---
status: pending
tags: []
subject: Dermatology
topic: Eczema And Dermatitis
up: 22
---

# Pompholyx

### Pompholyx (Dyshidrotic Eczema)

Pompholyx, also commonly referred to as dyshidrotic eczema, is a distinctive, chronic, and relapsing form of vesicular hand eczema and foot eczema. It is characterized by the sudden eruption of intensely pruritic, deep-seated vesicles. 

#### Clinical Features
The clinical presentation of pompholyx is highly characteristic and usually allows for a straightforward clinical diagnosis.

*   **Morphology:** Presents as clear, deep-seated vesicles that classically resemble **"sago grains"**.
*   **Inflammatory response:** The vesicles are uniquely "bland looking" in their initial stages; erythema and [[inflammation]] are conspicuously absent.
*   **Distribution:** Bilateral and symmetrical involvement. It predominantly affects the palms, the soles, and the lateral aspects (sides) of the digits (fingers and toes).
*   **Associated Symptoms:** 
    *   Intense pruritus (itching) usually precedes and accompanies the eruption.
    *   Often associated with concomitant [[hyperhidrosis]] (excessive sweating).
*   **Disease Course:** Each episode of the disease is generally self-limiting, but fresh crops of vesicles develop successively, leaving the patient symptomatic for prolonged periods. As the vesicles resolve, they dry up and can lead to desquamation, peeling, and fissuring.

> [!warning] Diagram Alert
> Illustration of a hand showing deep-seated vesicles on the palms and lateral aspects of the fingers resembling tapioca or sago grains

#### Etiology and Triggers
While the exact cause is multifactorial and often considered an endogenous eczema, several exogenous triggers and associations have been identified:
*   **Hyperhidrosis:** Excessive sweating is a major exacerbating factor.
*   **Contact Allergens:** Ingestion or contact with certain metals, notably [[cobalt]], has been implicated. A low cobalt diet may benefit some patients.
*   **Secondary Reactions:** Can occasionally manifest as an id eruption (an autoeczematization reaction to a distant fungal infection, such as [[tinea pedis]]).

#### Histopathology
If a biopsy is performed, the microscopic findings correlate with the clinical stage of the eczema.
*   **Key Findings:** The hallmark is **intraepidermal spongiotic vesiculation** and pustulation. The prominent spongiosis (intercellular edema) leads to the formation of the characteristic tense, deep-seated intraepidermal blisters.

#### Complications
*   **Secondary bacterial infection:** The vesicles and subsequent fissures can become secondarily infected with pyogenic cocci (e.g., *[[Staphylococcus aureus]]*), leading to pustules, crusting, and increased pain.

#### Management and Treatment
Treatment strategies are aimed at reducing inflammation, managing severe flares, and preventing secondary infections.

| Treatment Modality | Specific Agents / Interventions | Clinical Rationale |
| :--- | :--- | :--- |
| **General Measures** | Wet compresses using 1 in 8,000 potassium permanganate | Helps to dry out the oozing vesicles and has mild antiseptic properties. |
| **Topical Therapy** | Potent [[Topical and Systemic Corticosteroids\|corticosteroids]] combined with antibiotics (e.g., clobetasol propionate 0.05% + [[gentamicin]], or betamethasone dipropionate + gentamicin) | Reduces local inflammation while preventing or treating superficial secondary bacterial infection. |
| **Systemic Therapy** | Oral [[prednisolone]] (30 to 40 mg daily or equivalent) | Used for severe, acute flares. Administered until clinical remission is achieved. |
| **Targeted Interventions** | Systemic antibiotics | Prescribed based on culture and sensitivity if a definitive secondary infection is present. |
| **Adjunctive Options** | Botulinum toxin A injections | Used to treat concomitant hyperhidrosis, which can lead to regression of relapsing dyshidrotic eczema. |

**Mnemonic for Pompholyx / Dyshidrotic Eczema:** 
**SAGO** 
**S**ymmetrical distribution 
**A**cral involvement (Palms, soles, lateral digits) 
**G**rains of sago (Deep-seated vesicles) 
**O**ozing and scaling upon resolution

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
