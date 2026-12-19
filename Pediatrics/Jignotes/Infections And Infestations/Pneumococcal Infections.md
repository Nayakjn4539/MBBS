---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 222
---

# Pneumococcal Infections

**Pneumococcal infections** are caused by **Streptococcus pneumoniae**, a frequent inhabitant of the upper respiratory tract and a major cause of morbidity and mortality in children, particularly affecting the respiratory system and the central nervous system.

#### Etiology and Epidemiology
*   **Organism:** *Streptococcus pneumoniae* (also known as pneumococcus) is a **gram-positive, capsulated diplococcus**. Based on the composition of its capsular polysaccharide, there are around ninety recognized serotypes.
*   **Epidemiology:** More than 90% of children under 5 years of age are colonized with pneumococci in their respiratory tract at some point.
*   **Transmission:** The infection is spread via **droplet infection**.
*   **High-Risk Groups:** Children with **asplenia**, **[[sickle cell disease]]**, and those in **[[Immunization during illness#Immunocompromised States|immunocompromised states]]** are particularly susceptible to severe pneumococcal disease.

#### Pathogenesis
*   Under normal circumstances, the lower respiratory tract is protected by defense mechanisms such as **ciliary movements** and the **epiglottic reflex**. 
*   Conditions that alter these defenses, such as a preceding **viral infection** or **allergy**, predispose the child to pneumococcal invasion. 
*   The **capsular polysaccharide** of the bacteria possesses strong **anti-phagocytic properties**, which facilitates the spread of the infection and evasion of the host immune system.
*   Common sites of involvement include the lungs, middle ear, and the central nervous system (CNS).

#### Clinical Manifestations
The clinical presentation depends largely on the site of involvement and whether the disease is non-invasive or invasive.

*   **Non-invasive Disease:**
    *   **Upper respiratory tract infection**: Presents predominantly as **[[acute otitis media]]**, **sinusitis**, or **tonsillopharyngitis**.
*   **Invasive Pneumococcal Disease (IPD):**
    *   **[[Pneumococcal Pneumonia]]**: Often presents as a classical **lobar pneumonia**. The onset is usually abrupt with chills, high fever, headache, and cough. The cough may initially be dry but can later produce **thick, rusty sputum**. Children may exhibit rapid respiration, dyspnea, grunting, chest indrawing, and sometimes cyanosis. Physical examination typically reveals signs of **lung consolidation** (diminished air entry, bronchial breathing, crepitations). Lower lobe pneumonia can present with referred abdominal pain, while apical pneumonia may present with meningismus. Complications include **[[pleural effusion]]** and **empyema**.
    *   **[[Pneumococcal Meningitis]]**: A very serious manifestation that can lead to high mortality and significant morbidity. Sequelae can include **[[Somatotropes|intellectual disability]]**, **seizure disorder**, and **[[blindness]]**.
    *   **Other Invasive Conditions**: These include **bacteremia**, **[[Sepsis|septicemia]]**, **osteomyelitis**, **[[septic arthritis]]**, and **[[infective endocarditis]]**.

#### Diagnosis
*   **Culture:** The definitive diagnosis is established by culturing *Streptococcus pneumoniae* from the site of infection (e.g., throat swab, blood culture, or cerebrospinal fluid).
*   **Gram Stain:** Examination of the **[[cerebrospinal fluid]]** (CSF) sediment or other appropriate specimens may reveal the characteristic **gram-positive, lanceolate, and encapsulated diplococci**.
*   **Radiology:** A chest X-ray in cases of pneumonia classically reveals **lobar consolidation**.
*   **Antigen Detection:** Rapid diagnostic tests, such as the demonstration of polysaccharide antigen in urine and blood, are available but may lack sufficient specificity as they can also be positive in children who are merely carriers in the throat.

#### Treatment
*   **Antibiotic Therapy:** **[[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin]]** (such as parenteral benzylpenicillin or aqueous crystalline Penicillin G) has traditionally been the drug of choice for susceptible strains. 
*   **Resistant Strains:** With the increasing prevalence of penicillin-resistant pneumococci, antibiotic choice should ideally be guided by culture and sensitivity testing. 
    *   For oral therapy in non-severe cases: **Macrolides** (e.g., azithromycin, clarithromycin), **trimethoprim-sulphamethoxazole**, **clindamycin**, and **amoxicillin-clavulanic acid** are alternatives.
    *   For severe or invasive infections (like meningitis or resistant pneumonia): **Third-generation cephalosporins** (e.g., **ceftriaxone** or **cefotaxime**) are used. If the strain is highly resistant to beta-lactam drugs, **[[vancomycin]]** must be added.

#### Prevention
Prevention of IPD is highly effective through vaccination.
*   **Pneumococcal Conjugate Vaccine (PCV):** E.g., PCV10 and PCV13. These induce local mucosal immunity, decrease nasopharyngeal carriage, and can be administered to infants under 2 years of age. It is a routine part of immunization schedules starting at 6 weeks of age.
*   **Pneumococcal Polysaccharide Vaccine (PPV23):** Used in high-risk children older than 2 years of age (e.g., those with asplenia, chronic diseases, or HIV).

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
