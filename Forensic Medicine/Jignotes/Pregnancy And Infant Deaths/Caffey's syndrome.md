---
status: pending
tags: []
subject: Forensic Medicine
topic: Pregnancy And Infant Deaths
up: 171.1
Date: 2026-04-06
Time: 21:34
video link:
---


**Caffey's Syndrome** (also widely known as [[Battered Baby Syndrome]], Caffey-Kempe Syndrome, Maltreatment Syndrome, or Child Abuse Syndrome) is a clinical condition characterized by repetitive, non-accidental physical injuries inflicted on a child, usually by a parent or a guardian. In addition to physical trauma, it may also encompass the non-accidental deprivation of nutrition, care, and affection.

### Epidemology and Victim Profile

- **Age:** Usually affects children less than 3 years of age.
- **Sex:** Slightly more common in males (55% to 63%).
- **Position in Family:** Often the eldest or the youngest child, and frequently an illegitimate or unwanted child.
- **Caretaker Profile:** Parents or guardians often belong to a low socioeconomic group or broken families, and may have a history of alcoholism, drug addiction, psychiatric deviations, financial stress, or a criminal record.

### Classical Clinical Features

The diagnosis of Caffey's syndrome heavily relies on the history and the pattern of presentation:

1. **Discrepancy in History:** There is an obvious discrepancy between the severe nature of the injuries and the trivial explanation offered by the parents.
2. **Delayed Medical Attention:** An unexplained delay between the occurrence of the injury and seeking medical advice.
3. **Repetitive Injuries:** A constant feature is the repetition of injuries at different dates, progressively worsening from minor to severe.

_Mnemonic to remember the clinical presentation and features of Caffey's Syndrome:_ **CHILD ABUSE**

- **C** - **C**ontradictory history offered by parents
- **H** - **H**ead injuries (Subdural hemorrhage is common)
- **I** - **I**nappropriate delay in seeking medical care
- **L** - **L**aceration of the upper lip mucosa (torn frenulum)
- **D** - **D**ifferent stages of healing (bruises and fractures)
- **A** - **A**ge usually less than 3 years
- **B** - **B**urns, bites, and bruises
- **U** - **U**nwanted, illegitimate child or low socioeconomic status
- **S** - **S**keletal injuries (epiphyseal/metaphyseal chipping)
- **E** - **E**vidence of recurrent/repetitive trauma

### Pattern of Injuries

The injuries in Caffey's Syndrome are typically multiple and in various stages of healing.

**1. Surface / Soft Tissue Injuries**

- Multiple bruises, abrasions, and lacerations of different ages.
- Presence of specific marks like human bite marks, pinch marks, and cigarette burns in hidden areas (e.g., buttocks, perineum).
- **Pathognomonic sign:** Laceration of the mucosa inside the upper lip, often near the centerline, resulting in a torn frenulum (caused by forceful feeding or gagging).

**2. Skeletal Injuries**

- Radiological examination (whole-body X-ray) is mandatory to detect hidden and old fractures in various stages of healing.
- Fractures commonly involve the ribs and long bones.
- **Characteristic X-ray findings:** Metaphyseal fragmentation, epiphyseal separation, or periosteal shearing (often resulting in "bucket-handle" or "corner" fractures) caused by violently pulling or twisting the child's limbs.

**3. Visceral and Head injury**

- **Head injury:** The most common cause of death in these children. It often manifests as subdural hemorrhage (SDH) and subarachnoid hemorrhage (SAH).
- **Abdominal Injuries:** Rupture of abdominal organs (like the liver or spleen) due to blunt trauma (punches or kicks) is the second most common cause of death.

>[!Warning] Diagram alert: 
>Body chart showing classical injury sites in Battered Baby Syndrome: torn upper lip frenulum, varied-age bruises on torso, cigarette burns on buttocks, and metaphyseal fractures on limbs.

### Differential Diagnosis

The radiological and physical manifestations of trauma must be differentiated from "brittle bone diseases" and metabolic conditions that cause abnormal skeletal fragility.

|Disease Category|Specific Conditions to Exclude|
|:--|:--|
|**Metabolic / Nutritional**|Scurvy, Rickets, Copper deficiency|
|**Congenital / Genetic**|Osteogenesis imperfecta, Congenital syphilis, Menke's syndrome|
|**Pathological Bone Conditions**|Osteomyelitis, Leukemia, Juvenile osteoporosis, Infantile cortical hyperostosis (Caffey's disease)|

_(Note: Caffey's Syndrome refers to child abuse, whereas Caffey's Disease refers to infantile cortical hyperostosis, a self-limiting inflammatory bone condition that acts as a differential diagnosis)._

### Related Subtopics & Variants

**1. Shaken Baby Syndrome (Whiplash Shaken Baby Syndrome)** A serious variant of child abuse resulting from extreme rotational movements and cranial acceleration-deceleration injuries produced by violently shaking the infant.

- _Predisposing factors:_ Infant's large head, weak neck muscles, and delicate bridging veins.
- _Classic Triad:_ Encephalopathy, Subdural Hematoma (SDH), and Retinal Hemorrhages. External injuries may be completely absent.

**2. [[Munchausen Syndrome by Proxy]]** A dangerous psychiatric variant of child abuse where a parent (usually the mother) intentionally fabricates, exaggerates, or induces illness in the child to gain medical attention and sympathy. Methods include mixing blood in the child's urine, administering insulin to cause hypoglycemia, suffocating the child to induce cyanosis, or administering laxatives.

**3. Cinderella Syndrome** A behavioral pattern where parents target only one specific child in the family (usually the eldest or the youngest) for continuous battering and abuse, while completely sparing the other siblings.

### Medicolegal Aspects

- **Criminal Liability:** The perpetrators are criminally liable under the Bharatiya Nyaya Sanhita (BNS) / Indian Penal Code (IPC) for offenses ranging from voluntarily causing hurt/grievous hurt, to culpable homicide or murder, depending on the severity and outcome of the injuries.
- **Mandatory Reporting:** Medical practitioners are legally and ethically bound to report suspected cases of child abuse to the police immediately. If sexual abuse is suspected alongside physical abuse, it attracts mandatory reporting under the Protection of Children from Sexual Offences (POCSO) Act.
- **Protective Custody:** The priority of the attending physician is to admit the child to the hospital to separate them from the abusive environment and ensure their safety.

### Autopsy Findings

- **External Examination:** May reveal a malnourished, unkempt child. Multiple bruises of varying colors (indicating different ages of infliction), grouped abrasions, pinch marks, and typical cigarette burns.
- **Internal Examination:**
    - **Head:** Subdural hemorrhage (SDH) and subarachnoid hemorrhage (SAH) are remarkably common, often with concurrent cerebral edema and skull fractures.
    - **Thorax/Abdomen:** Multiple healing rib fractures with callus formation. Internal bleeding due to laceration of the liver, spleen, or intestines.
    - **Limbs:** Sectioning of the bones will reveal sub-periosteal hemorrhages and metaphyseal/epiphyseal injuries.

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
