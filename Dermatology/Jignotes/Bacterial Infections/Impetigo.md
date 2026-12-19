---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 46
---

# Impetigo

Impetigo is a highly contagious, superficial bacterial infection of the [[epidermis]], predominantly affecting children. It is classified as a non-follicular pyoderma. 

#### Classification and Etiology
There are two main clinical variants of impetigo, which differ slightly in their etiology and clinical presentation:

| Feature | Non-bullous impetigo ([[Impetigo\|Impetigo contagiosa]]) | Bullous impetigo |
| :--- | :--- | :--- |
| **Causative Organisms** | [[Staphylococcus aureus]] and/or Group A Streptococcus (*Streptococcus pyogenes*) | Purely Staphylococcus aureus (specifically phage group II, type 71) |
| **Pathogenesis** | Direct bacterial invasion | Localized production of epidermolytic toxin causing epidermal lysis |
| **Primary Lesion** | Small reddish macule that rapidly becomes a thin-roofed vesicle | Vesicle enlarging rapidly to form a flaccid bulla |
| **Crust Morphology** | Thick, honey-colored crusts with a "stuck-on" appearance | Thin, varnish-like crusts after the roof of the bulla collapses |
| **Exudate** | Raw, oozing area under the crust | Initially clear fluid turning turbid; features the Hypopyon sign (pus collection in lower half) |
| **Common Sites** | Face (perinasal area, perioral area) and extremities | Widely and irregularly distributed, favoring the trunk and face |
| **Complications** | Post-streptococcal glomerulonephritis | [[Staphylococcal scalded skin syndrome]] (SSSS), rare regional lymphadenopathy |

> [!warning] Diagram Alert
> visual comparison of honey-colored crusts on the perioral area in non-bullous impetigo versus flaccid bullae with the hypopyon sign on the trunk in bullous impetigo

#### Clinical Features
*   **Non-bullous impetigo**: The lesions often start at sites of minor skin trauma. Once the vesicle ruptures, the dried serum and bacterial debris form the characteristic honey-colored crusts. Morphological variants exist, including impetigo circinata, impetigo annularis, and impetigo follicularis.
*   **Bullous impetigo**: The flaccid bullae easily collapse, collecting the fluid into folds. They may heal in the center, leaving behind annular plaques. 

#### Investigations
Diagnosis is usually established clinically, but the following laboratory tests can confirm the diagnosis and guide management in refractory cases:
*   **Gram stain**: Smears of the pus or vesicular fluid show polymorphs with intracellular and extracellular Gram-positive cocci clustered together (indicating *Staphylococcus*) or in chains (indicating *Streptococcus*).
*   **Bacterial culture and Sensitivity**: Indicated if the patient fails to respond to empiric treatment to rule out antibiotic resistance (e.g., [[Staphylococcal infections|MRSA]]).
*   **[[Urine examination]]**: Crucial in pediatric patients with non-bullous impetigo to monitor for signs of Post-streptococcal glomerulonephritis.
*   **Hemogram**: May reveal polymorphonuclear leukocytosis.

#### Treatment and Management
**General Measures**
*   **Local hygiene**: Regular cleaning with soap and water is paramount. 
*   **Crust removal**: Gentle removal of bacteria-laden crusts and debris using saline compresses or potassium permanganate compresses helps improve the penetration of topical therapies.

**Topical Therapy (For mild/localized disease)**
Applied to localized lesions after crust removal:
*   [[Mupirocin]] (highly effective, particularly active against MRSA)
*   Sodium fusidate / [[Fusidic acid]]
*   Ozenoxacin
*   Nadifloxacin

**Systemic Therapy (For extensive/bullous/recurrent disease)**
Systemic antistaphylococcal agents are preferred for children with widespread or bullous disease:
*   [[Cloxacillin]] or Flucloxacillin
*   Amoxicillin-clavulanic acid
*   Cephalexin (or other first-generation cephalosporins)
*   [[Erythromycin]] or other macrolides (useful for patients with a penicillin allergy)
*   Procaine penicillin (administered intramuscularly for 7-10 days if required)

***

**Mnemonic to remember Impetigo features: CRUSTS**
**C** - **Contagious** (highly infectious among children)
**R** - **Red macules** rapidly progress to vesicles and bullae
**U** - **Upper epidermis** (subcorneal) is the level of infection
**S** - **Staphylococcus aureus** and **[[Streptococcus pyogenes]]**
**T** - **Topical mupirocin** for localized cases
**S** - **Systemic antibiotics** (like cephalexin) for extensive/bullous cases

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
