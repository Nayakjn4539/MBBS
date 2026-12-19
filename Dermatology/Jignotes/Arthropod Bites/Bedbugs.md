---
status: pending
tags: []
subject: Dermatology
topic: Arthropod Bites
up: 99
---

# Bedbugs

### Bedbug Bites (Cimicosis)

#### Etiology and Epidemiology
Bedbugs are true bugs belonging to the order Hemiptera. They are characterized by their flat, oval bodies and retroverted mouthparts which are specifically adapted for taking blood meals. 

There are two primary species of bedbugs that infest humans:
*   **Cimex lectularius**: The most common species found in temperate climates.
*   **Cimex hemipterus**: The most common species found in tropical climates; slightly longer in size compared to its temperate counterpart.

**Characteristics and Behavior:**
*   Both species appear reddish-brown and are approximately the size of a tick.
*   They reproduce via **traumatic insemination**, a process where the male punctures the female's body cavity to deposit sperm.
*   Bedbugs typically hide in cracks, crevices, and clothing during the day and descend to feed on human hosts while they sleep.
*   They frequently infest bats and birds, and these animal hosts may be the primary source of the infestation within a home.

#### Clinical Features
The bites from bedbugs (Cimicosis) produce distinctive cutaneous reactions, though the severity depends on the individual's immune response to the bug's saliva.

*   **"Breakfast, Lunch, and Dinner" Sign**: Bedbugs characteristically bite in a sequential, linear row. This grouping of sequential bites is a hallmark clinical sign.
*   **Lesion Morphology**: Bites often present as pruritic, erythematous macules, papules, or wheals. They may mimic [[urticaria]] or [[papular urticaria]].
*   **Blistering**: In some individuals, bullous reactions or severe urticarial reactions can occur.
*   **Eyelid Swelling**: Unilateral swelling of the eyelid is a commonly described and distinct sign of bedbug bites, particularly in children.

> [!warning] Diagram Alert
> Clinical photograph or illustration of sequential bedbug bites in a linear "breakfast, lunch, and dinner" pattern on the skin alongside an engorged bedbug

#### Disease Transmission 
Unlike many other blood-sucking arthropods, bedbugs are not major vectors for human disease. However, they have been suggested as possible vectors for certain systemic infections, although current clinical data remains sparse:
*   **[[Chagas Disease|Chagas' disease]]**
*   **[[Hepatitis B]]**

#### Management and Eradication
Managing Cimicosis requires treating both the patient's symptomatic skin lesions and aggressively eradicating the environmental infestation.

**1. Environmental Control (Primary Management)**
*   **Source Elimination**: Eradicate any bird nests or bat roosts in or around the home, as these are common primary reservoirs.
*   **Physical Exclusion**: Seal all cracks, crevices, and baseboards where bugs hide.
*   **Insecticides**: Treat the infested areas with insecticides such as dichlorvos or [[permethrin]]. 
    *   *Note*: Standard insecticides often have poor residual effects on materials like mud bricks, wood, and fabric, frequently necessitating repeated treatments. 
    *   **Microencapsulation** of insecticides significantly enhances their persistence and efficacy.
*   **Barrier Protection**: The use of **permethrin-impregnated bednets** is highly effective, especially in tropical climates.

**2. Emerging Systemic Therapies**
*   **Oral [[Ivermectin]]**: Used as a novel, adjunctive measure. When a patient takes 200 µg/kg of oral ivermectin, bedbugs that feed on the human within 3 hours experience a 63% mortality rate. Furthermore, any surviving mites are rendered unable to complete their life cycle.

| Clinical Finding / Action | Specifics |
| :--- | :--- |
| **Primary Lesions** | Pruritic papules, wheals, or bullae |
| **Pathognomonic Pattern** | Clustered in a linear row ("Breakfast, lunch, and dinner") |
| **Pediatric specific sign** | Unilateral eyelid swelling |
| **Primary Insecticides** | Dichlorvos, Permethrin (Microencapsulated preferred) |
| **Systemic Adjuvant** | Oral Ivermectin (200 µg/kg) |

#### Mnemonic for Bedbugs
To easily remember the key facts about bedbugs, remember the word **BEDS**:
*   **B**reakfast, lunch, and dinner sign (classic linear bite pattern)
*   **E**yelid swelling (common unilateral presentation in children)
*   **D**ichlorvos and permethrin (insecticides needed for environmental control)
*   **S**ources include bats and birds / **S**ystemic ivermectin kills feeding bugs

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
