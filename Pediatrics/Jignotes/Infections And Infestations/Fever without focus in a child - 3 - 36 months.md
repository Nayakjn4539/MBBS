---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 191
---

# Fever without focus in a child - 3 - 36 months

### Fever without focus in Children (3 to 36 months)

**Definition**
Fever without focus (FWF) or acute fever of unknown origin is a common clinical presentation characterized by a rectal temperature greater than 38°C (100.4°F) where no clear localized source of infection can be identified after a thorough clinical history and physical examination. 

**Etiology and Epidemiology**
*   **Viral Infections**: The vast majority of young children presenting with fever without an apparent focus have benign, self-limiting viral infections. 
*   **Serious Bacterial Infections (SBI)**: Approximately 3% of children older than 3 months who present with a temperature >39°C and FWF harbor an underlying serious bacterial infection.
*   **Common Hidden Foci**:
    *   **Urinary tract infection (UTI)**: UTIs can be entirely asymptomatic in young children except for the presence of fever and occasional vomiting; actively excluding a UTI is essential in a well-appearing child with FWF.
    *   **[[Pneumonia]]**: Classical lobar pneumonia may present atypically with high fever and abdominal pain, with little or nothing in the way of respiratory symptoms initially.
    *   **[[Acute Bacterial Meningitis|Meningitis]]**: This is a primary differential diagnosis for febrile convulsions, and typical meningitic signs (like a stiff neck) are not always present in very young children.
    *   **Endemic Infections**: In endemic areas like India, [[Malaria]] and [[Dengue]] must be actively evaluated in a child presenting with FWF.

**Clinical Assessment**
The fundamental goal is to differentiate a self-limiting viral illness from a potentially life-threatening serious bacterial infection.

*Mnemonic for Signs of Toxicity*: **ABCD** (Pointers toward an SBI)
*   **A** - **Activity**: Assess if the child is lethargic, irritable, or unable to be comforted.
*   **B** - **Breathing difficulties**: Look for tachypnea, chest recession, or grunting.
*   **C** - **Color**, **Cry**, and **Circulation**: Note pale skin, high-pitched cry, cold peripheries, or impaired capillary refill.
*   **D** - **Decreased urine output**: Assess for signs of dehydration such as passing fewer than 4 nappies/day or decreased oral fluid intake.

> [!warning] Diagram Alert
> Algorithm for the evaluation and management of fever without focus in children 3 to 36 months of age

**Investigations**
The diagnostic approach depends on the degree of toxicity and the height of the fever. 

| Clinical State | Recommended Investigations |
| :--- | :--- |
| **Toxic-appearing child** | A full septic screen is mandatory before administering antibiotics. <br> - Complete blood count (CBC) <br> - [[C-Reactive Protein#C-Reactive Protein\|C-reactive protein]] (CRP) or [[ESR\|Erythrocyte sedimentation rate]] (ESR) <br> - [[Methods for detection of bacteraemia\|Blood culture]] <br> - Urine culture <br> - [[Lumbar puncture]] (to examine [[Cerebrospinal fluid]]) |
| **Non-toxic, Temp > 39°C** | - Obtain a clean catch specimen for Urine analysis and Urine culture to rule out UTI. <br> - Consider CBC and Blood culture if the child is unimmunized or at high risk. |
| **Endemic Regions** | - [[Myelophthisic Anemia#Peripheral Blood Smear\|Peripheral blood smear]] for malaria parasite. <br> - Dengue serology. |

*Note: A positive C-reactive protein along with relative thrombocytosis and leukocytosis are strong clinical pointers toward a serious bacterial infection.*

**Management**

**1. Toxic-Appearing Child**
*   Assume the presence of [[Sepsis|septicemia]], meningitis, or pneumonia.
*   Admit to the hospital for close observation and monitoring.
*   Perform a full septic screen, then immediately initiate empirical intravenous antibiotics (e.g., cefotaxime or ceftriaxone) while awaiting culture results.
*   Provide supportive care, including an intravenous fluid bolus if the child is in [[shock]] or poorly perfused.

**2. Non-Toxic Appearing Child**
*   A "wait-and-see" approach is an acceptable policy if the child is not very ill.
*   Avoid empirical antibiotics as they may mask the diagnosis of serious conditions such as meningitis or [[infective endocarditis]]. 
*   Administer antipyretics like [[paracetamol]] for symptomatic relief.
*   Provide a "safety net" plan, advising parents to return immediately in the event of a clinical change, deterioration, or if a purpuric rash develops.
*   Observe the child closely; the characteristic rash of many viral infections may only appear after hours or days of fever.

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
