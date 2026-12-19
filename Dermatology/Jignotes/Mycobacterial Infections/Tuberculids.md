---
status: pending
tags: []
subject: Dermatology
topic: Mycobacterial Infections
up: 71
---

# Tuberculids

### Overview of Tuberculids

Tuberculids are a unique group of bilaterally symmetric skin eruptions associated with an underlying or silent systemic focus of [[tuberculosis]]. They do not represent a direct local infection of the skin; rather, they are a cutaneous hypersensitivity reaction to the hematogenous dissemination of [[Mycobacterium tuberculosis]] or its antigens from a distant primary site. 

Because these patients possess a robust, high [[Cell Mediated Immunity]] against the bacilli, the organisms are rapidly destroyed in the skin. Consequently, standard bacterial cultures and acid-fast bacilli stains of these skin lesions are characteristically negative, though [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] testing may occasionally detect fragmented mycobacterial DNA.

### Diagnostic Criteria

The diagnosis of a tuberculid is strictly based on the fulfillment of a specific constellation of clinical and laboratory criteria:
1. **Characteristic clinical morphology**: Presence of a recognized tuberculid phenotype.
2. **Positive immunologic testing**: A strongly positive tuberculin skin test (Mantoux test) or interferon-gamma release assay.
3. **Underlying focus**: Detection of a primary focus of tuberculosis elsewhere in the body (e.g., lungs, lymph nodes), although this may sometimes be occult or silent.
4. **Negative microbiological workup**: Absence of detectable Mycobacterium tuberculosis in the skin lesions by culture or acid-fast stains.
5. **Therapeutic response**: Complete resolution of the skin eruption upon initiation of systemic antituberculous therapy.

### Classification of Tuberculids

Based on the morphological presentation of the skin lesions, tuberculids are broadly classified into three major categories.

> [!warning] Diagram Alert
> flowchart showing the classification of tuberculids based on morphology into micropapular, papular, and nodular forms

| Morphology Type | Specific Clinical Entity | Key Characteristics |
| :--- | :--- | :--- |
| **Micropapular** | Lichen scrofulosorum | Grouped, asymptomatic, tiny papules mostly on the trunk. |
| **Papular** | Papulonecrotic tuberculid | Symmetrical, necrotic papules healing with varioliform scarring. |
| **Nodular** | Erythema induratum of Bazin | Deep-seated, tender nodules on the posterior calves that frequently ulcerate. |

*Mnemonic to remember the three main types of tuberculids:*
**L**et's **P**rotect **E**veryone!
* **L** = Lichen scrofulosorum
* **P** = Papulonecrotic tuberculid
* **E** = Erythema induratum of Bazin

---

### Detailed Clinical Phenotypes

#### 1. Lichen Scrofulosorum (Micropapular Tuberculid)
* **Clinical Features**: Presents as a generalized eruption of asymptomatic, closely grouped, flat-topped, or spiky micropapules. They are typically skin-colored to reddish-brown.
* **Distribution**: Primarily located on the trunk (abdomen, chest, and back) and occasionally the proximal extremities.
* **Associations**: Most commonly seen in children and young adults with strong immunity who have underlying [[extra-thoracic Tuberculosis#Tuberculous Lymphadenitis|tuberculous lymphadenitis]] or bone tuberculosis. 
* **Histopathology**: Reveals superficially located, non-caseating epithelioid cell granulomas centered around hair follicles and sweat ducts. 

#### 2. Papulonecrotic Tuberculid (Papular Tuberculid)
* **Clinical Features**: Characterized by recurrent crops of symmetrical, erythematous papules that develop central necrosis and crusting. 
* **Evolution**: The lesions heal spontaneously over a few weeks, characteristically leaving behind depressed, punched-out varioliform scars.
* **Distribution**: Predominantly affects the extensor surfaces of the extremities (elbows, knees, legs), buttocks, and lower trunk.
* **Histopathology**: Demonstrates a wedge-shaped area of dermal necrosis extending to the epidermis, surrounded by a palisading granulomatous infiltrate and accompanied by [[leukocytoclastic vasculitis]] or obliterative endarteritis.

#### 3. Erythema Induratum of Bazin (Nodular Tuberculid)
* **Clinical Features**: Presents as chronic, recurrent, deep-seated, violaceous, and tender subcutaneous nodules or plaques. Unlike [[erythema nodosum]], these lesions have a high tendency to undergo central necrosis and ulcerate, draining a serosanguinous fluid.
* **Distribution**: Classically involves the posterior aspect of the lower legs (calves), typically in young to middle-aged women.
* **Healing**: Ulcerated lesions heal slowly, leaving behind deep, atrophic, hyperpigmented scars.
* **Histopathology**: Shows a lobular panniculitis with prominent fat necrosis, granulomatous inflammation, and vasculitis of the small to medium-sized arterioles within the subcutaneous fat (often termed [[nodular vasculitis]]).

### Differential Diagnosis

It is crucial to differentiate Erythema induratum of Bazin from Erythema Nodosum, as they can present similarly on the lower extremities.

| Feature | Erythema Nodosum | Erythema induratum of Bazin |
| :--- | :--- | :--- |
| **Primary Location** | Anterior aspect of the lower legs (shins) | Posterior aspect of the lower legs (calves) |
| **Ulceration** | Never ulcerates | Frequently ulcerates |
| **Healing** | Heals without scarring | Heals with atrophic scarring |
| **Histopathology** | Septal panniculitis without vasculitis | Lobular panniculitis with vasculitis |
| **Course** | Acute, short-lived | Chronic, indolent, recurrent |

### Management and Treatment

Since tuberculids are an immunological reaction to an internal focus of Mycobacterium tuberculosis, localized dermatological treatments are ineffective on their own.

* **First-line Therapy**: Systemic antituberculous therapy is mandatory and curative.
* **Regimen**: A standard multidrug regimen, matching the local protocols for pulmonary or extrapulmonary TB (e.g., intensive phase with [[Isoniazid]], [[Rifampicin]], [[Pyrazinamide]], and [[Ethambutol]] for 2 months, followed by a continuation phase with Isoniazid and Rifampicin for 4 months).
* **Clinical Response**: The cutaneous lesions typically show a dramatic and rapid response, often beginning to clear within a few weeks of initiating the multidrug chemotherapy. Failure to respond within 6 weeks should prompt re-evaluation of the diagnosis or investigation for drug-resistant tuberculosis.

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
