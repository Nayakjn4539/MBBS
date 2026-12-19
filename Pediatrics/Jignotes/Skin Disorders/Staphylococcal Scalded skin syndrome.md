---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 533
---

# Staphylococcal Scalded skin syndrome

### Staphylococcal Scalded Skin Syndrome (SSSS)

Staphylococcal Scalded Skin Syndrome (SSSS) is an acute, potentially life-threatening pediatric dermatological emergency mediated by the hematogenous spread of an exotoxin. 

#### Etiology and Pathogenesis
*   **Causative Organism**: The condition is caused by *[[Staphylococcus aureus]]* (specifically Group II phage types).
*   **Source of Infection**: The initial focal infection is often extracutaneous. The source may not always be obvious but can originate from the [[nasopharynx]], umbilicus (in neonates), a urinary tract infection, conjunctiva, a cutaneous wound, [[otitis media]], or pneumonitis. It can also arise as a severe complication of bullous impetigo.
*   **Toxin Mechanism**: *Staphylococcus aureus* produces an exotoxin that acts systemically. 
*   **Histopathology**: The exotoxin targets the upper layer of the [[epidermis]], causing a superficial split or cleavage in the skin. 
*   **Sterile Lesions**: Because the blistering is strictly toxin-mediated rather than caused by direct bacterial invasion at the site, the fluid inside the resulting bullae is completely sterile.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of SSSS from localized staphylococcus aureus infection to systemic exotoxin release leading to upper epidermal cleavage and blister formation

#### Clinical Features
*   **Age of Onset**: It is most commonly seen in young children, specifically newborns and infants younger than 2 years of age.
*   **Prodromal Symptoms**: The child typically appears unwell with systemic signs such as [[fever]], irritability, rhinitis, or [[conjunctivitis]]. 
*   **Erythematous Phase**: The initial cutaneous symptom is tender erythema that is characteristically worse in the flexural areas and periorificial areas.
*   **Blistering and Desquamation**: This is rapidly followed by the eruption of large, flaccid bullae. These blisters have a very thin roof comprising only the upper epidermis and are extremely fragile. They rupture easily, leading to superficial peeling of the skin in thin sheets, producing a "scalded" appearance.
*   **Denuded Skin**: Separation of the blisters leaves large, moist, glistening, and extremely painful raw areas. Total desquamation can occur. 
*   **Mucosal Sparing**: A crucial diagnostic feature is that the mucous membranes are generally *not* involved in SSSS.

#### Mnemonic for SSSS
To remember the key features of SSSS, use the mnemonic **SCALD**:
*   **S**taphylococcus aureus exotoxin
*   **C**leavage of the upper epidermis
*   **A**ll mucous membranes are spared
*   **L**arge, flaccid, sterile bullae
*   **D**esquamation (peeling in thin sheets)

#### Differential Diagnosis
In neonates, SSSS may be confused with [[Epidermolysis Bullosa]] (EB), while in older children, it must be differentiated from [[Toxic Epidermal Necrolysis]] (TEN). 

| Feature | Staphylococcal Scalded Skin Syndrome | Toxic Epidermal Necrolysis |
| :--- | :--- | :--- |
| **Level of Skin Split** | Upper epidermis | Lower epidermis |
| **Mucous Membranes** | Spared (generally not involved) | Involved |
| **Etiology** | Bacterial exotoxin (*Staphylococcus aureus*) | Usually a severe drug reaction |
| **Prognosis** | Generally rapid recovery without scarring | More serious illness with poorer prognosis |

#### Diagnosis
*   **Clinical Evaluation**: The diagnosis is primarily based on the typical clinical picture of tender erythema progressing to flaccid blisters and superficial peeling.
*   **Skin Biopsy**: If the diagnosis is in doubt (especially to rule out TEN), a skin biopsy is indicated. It will confirm the diagnosis by demonstrating that the cleavage/split is localized to the upper epidermis.

#### Management
SSSS is a potential medical emergency and requires prompt, aggressive care.
*   **Antimicrobial Therapy**: Prompt initiation of appropriate intravenous antibiotics (anti-staphylococcal agents) is required to eradicate the toxin-producing bacteria. Therapy is usually started parenterally and later transitioned to oral antibiotics.
*   **Local Skin Care**: Use of semi-occlusive dressings coated with petrolatum helps soothe the raw, denuded areas and ease the pain. Careful handling of the infant is necessary to prevent further mechanical blistering.
*   **Supportive Care**: 
    *   Strict maintenance of fluid and electrolyte balance.
    *   [[Thermoregulation]].
    *   Administration of appropriate [[Teratology and prescribing in pregnancy#Analgesics|analgesics]] to manage severe pain.

#### Prognosis
With prompt and appropriate treatment, the recovery is usually rapid. The superficial lesions heal completely without scarring.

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
