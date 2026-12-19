---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 197
---

# Measles

### Etiology and Epidemiology
*   **Causative Agent**: [[Measles virus]] (also known as [[Measles|Rubeola]]) is an RNA virus belonging to the genus Morbillivirus within the Paramyxoviridae family.
*   **Transmission**: Spread is highly contagious and occurs primarily via respiratory droplets. The secondary attack rate is up to 90% among susceptible close contacts.
*   **Period of Infectivity**: The patient is highly infectious from approximately 4 to 5 days before the onset of the rash until 4 days after its appearance.

### Pathogenesis
1.  **Entry and Dissemination**: The virus enters the host through the respiratory epithelium, multiplies, and causes a primary viremia.
2.  **Reticuloendothelial Involvement**: The virus lodges in the reticuloendothelial system, followed by a secondary viremia that disseminates the infection to the respiratory tract mucosa, gastrointestinal tract, and skin.
3.  **Pathological Hallmarks**: The infection induces exudation and proliferation of mononuclear cells. Characteristic findings include Hecht giant cell pneumonia (an interstitial pneumonitis) and multinucleated giant cells in lymphoid tissues like the appendix, known as Warthin-Finkeldey cells.

### Clinical Features
The clinical course is classically divided into four stages.

**1. Incubation Period**
Lasts for about 10 to 12 days without overt symptoms.

**2. Prodromal (Catarrhal) Stage**
Lasts 2 to 4 days and is characterized by a high fever, malaise, and respiratory symptoms.
*   **The "3 Cs" Mnemonic**: Remember the classic triad of **C**ough, **C**oryza, and **C**onjunctivitis.
*   Koplik spots: This pathognomonic enanthem appears on the buccal mucosa opposite the lower molars, usually on the 2nd or 3rd day of the prodrome. They appear as tiny grayish-white dots (resembling "grains of white salt") on a bright red background and fade as the rash appears.

**3. Stage of Rash (Exanthematous Stage)**
*   Appears on the 4th to 6th day of the illness, coinciding with a sudden spike in fever (often >40°C).
*   The maculopapular rash begins behind the ears and along the hairline, then rapidly spreads centrifugally to the face, neck, trunk, and extremities over 24 to 48 hours.

**4. Post-Measles Stage (Convalescence)**
*   The fever subsides as the rash reaches the lower limbs.
*   The rash fades in the exact order of its appearance, leaving behind a characteristic brownish pigmentation and fine branny desquamation (peeling of the skin) that may persist for weeks.

> [!warning] Diagram Alert
> flowchart illustrating the timeline of measles infection from the incubation period, to the prodromal phase with koplik spots, the exanthematous phase with descending rash, and finally the desquamation phase

### Complications
Measles causes transient [[immunosuppression]], leaving the child highly vulnerable to secondary infections for many weeks. Malnourished children, especially those with [[Vitamin A#Vitamin A Deficiency|Vitamin A deficiency]], are at the highest risk for severe complications and mortality.

*   **Respiratory System**: [[Otitis media]] is the most common complication. Bronchopneumonia (bacterial superinfection) is the most severe complication and the leading cause of measles-related mortality. Other respiratory complications include [[croup]] and viral pneumonitis.
*   **Central Nervous System (CNS)**:
    *   Acute measles encephalitis (presents with seizures and depressed conscious level).
    *   Subacute sclerosing panencephalitis (SSPE): A rare, progressive, and fatal degenerative CNS disorder that occurs years (typically 1 to 3 years or more) after the initial measles infection. It presents with behavioral changes, myoclonic jerks, seizures, and progressive dementia.
*   **Gastrointestinal Tract**: Severe [[Epidemiology & control of acute diarrheal disease|diarrhea]] and dysentery, which can exacerbate [[Immunization during illness#Malnutrition|malnutrition]].
*   **Ophthalmic**: [[Keratitis]], corneal ulceration, and potentially permanent [[blindness]], particularly in the setting of concurrent Vitamin A deficiency.
*   **Others**: Flare-up of underlying [[Tuberculosis#Pulmonary Tuberculosis|pulmonary tuberculosis]], severe stomatitis (mouth ulcers), and cancrum oris (Noma).

### Diagnosis
*   Diagnosis is predominantly clinical, based on the characteristic presentation of fever, the 3 Cs, Koplik spots, and the descending maculopapular rash.
*   Laboratory confirmation is achieved by detecting Measles IgM antibody in the serum or demonstrating a fourfold rise in specific IgG antibodies in paired acute and convalescent sera. 

### Management
There is no specific antiviral therapy for measles; treatment is entirely supportive and focuses on preventing complications.

*   **Supportive Care**: Maintenance of hydration, soft diet, antipyretics (e.g., paracetamol) for fever, and tepid sponging.
*   **Vitamin A supplementation**: Mandated for all children with measles to prevent eye complications and reduce overall mortality. 
    *   Dose: 100,000 IU for infants <1 year; 200,000 IU for children >1 year, given orally as a single dose. It should be repeated if there are clinical signs of [[xerophthalmia]].
*   **Antimicrobial Therapy**: Antibiotics are not used routinely but are strictly indicated if there is evidence of secondary bacterial infections like [[pneumonia]] or otitis media.
*   **Isolation**: The patient should be isolated for at least 4 days after the onset of the rash to prevent transmission.

### Prevention and Post-Exposure Prophylaxis
**Active Immunization**:
*   Routine vaccination is the cornerstone of prevention. The live-attenuated measles vaccine is given either standalone or combined as the MR vaccine (Measles, Rubella) or MMR vaccine (Measles, Mumps, Rubella).
*   Under standard immunization schedules, the first dose is given at 9 months of age, followed by a second dose/booster at 15–18 months (or 16-24 months).

**Post-Exposure Prophylaxis**:
*   **Vaccine**: Can be administered within 72 hours of exposure to unimmunized children >6-12 months of age to abort or modify the illness.
*   **Immunoglobulin**: Administered at a dose of 0.5 mL/kg IM within 72 hours of exposure. This is specifically indicated for high-risk contacts irrespective of immune status, such as immunocompromised children, pregnant women, and infants <6 months of age.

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
