---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 214
---

# Influenza

### Etiology and Epidemiology
- The disease is caused by the [[influenza virus]] types A, B, and C. 
- It occurs as a seasonal infection typically striking in the autumn and winter months, though in tropical climates like India, it can occur year-round with several peaks.
- **Influenza A:** This type is classified according to two key proteins:
  - **Haemagglutinin (H1–H3):** Important for viral infectivity and attachment to the host immune system.
  - **Neuraminidase (N1, N2):** Determines viral replication and is the primary target for antiviral drugs.
  - Pandemic strains like A/H1N1 (commonly referred to as "Swine flu") belong to this category and can cause widespread global pandemics.
- **Influenza B:** Also expresses neuraminidase and is susceptible to antivirals. It is more commonly associated with severe myalgia.
- **Influenza C:** Causes a very mild, non-epidemic infection.

### Transmission
- **Mode of spread:** Highly infectious, primarily transmitted from person to person via respiratory droplet transmission (coughing or sneezing by infected individuals).
- **Fomites:** Transmission can also occur by touching contaminated objects and subsequently touching the mouth or nose.
- **Incubation period:** Short, typically 1 to 3 days.

### Clinical Features
Symptoms exhibit an abrupt onset and typically remit in 5–7 days in uncomplicated cases.
- **Classic Symptoms:**
  - Sudden onset of high-grade fever with chills or rigors.
  - Cough, coryza, and sore throat.
  - Headache and bodyache.
  - Myalgia and acute myositis (calf muscle tenderness is notable, making the child unable to walk; elevated [[creatine kinase]] may be seen, especially with Influenza B).
  - Gastrointestinal symptoms: Abdominal pain, vomiting, and less commonly, diarrhea.

#### High-Risk Children and "Red Flag" Signs
Children falling into high-risk categories or displaying red flag signs require urgent attention:
- Somnolence or altered sensorium.
- High and persistent fever.
- Inability to feed well.
- [[Seizures|Convulsions]].
- Shortness of breath or difficulty in breathing.
- Immunocompromised state.

### Complications
In vulnerable groups or severe cases, the disease can be severe or fatal.
- **Respiratory:** Rapidly progressive respiratory failure developing 3–5 days after symptom onset, principally due to viral pneumonitis. Secondary bacterial super-infection (pneumonia) occurs in about a third of cases, notably with Pneumococcus, Haemophilus influenzae type B, and Staphylococcus.
- **Cardiac:** Rarely, frank and rapidly fatal [[myocarditis]] occurs.
- **Neurological:** A necrotizing encephalopathy characterized by widespread changes in the brain stem, thalamus, and cerebellum (with normal [[cerebrospinal fluid]] and negative virological studies in CSF). There is also a slight increase in the incidence of [[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy|Guillain-Barré syndrome]] and febrile seizures.
- **Systemic:** Multi-organ failure may supervene, and severe cases may require extracorporeal membrane oxygenation.

### Investigations
- **Virology:** A respiratory sample (such as a throat swab or nasopharyngeal aspirate) should be collected within 4–5 days of illness onset. Identification of specific strains (e.g., H1N1) requires hospital laboratory testing.
- **Other baseline tests:** Urea and electrolytes are only needed if there is severe vomiting or dehydration. Blood cultures are indicated if secondary bacterial septicaemia is suspected. Creatine kinase may be elevated in children with severe myalgia.

### Management
> [!warning] Diagram Alert
> Flowchart detailing the stepwise management of uncomplicated vs. complicated influenza in children including red flag signs and antiviral initiation

#### Supportive Therapy
- **General Care:** Avoid schooling or work for 7 days when sick, and ensure proper household ventilation.
- **Fever Control:** Antipyretics like [[paracetamol]] are used for fever.
- **Respiratory Support:** Oxygenation and mechanical ventilator support as needed for respiratory failure.
- **Antibiotics:** Only indicated if there is an associated community-acquired bacterial pneumonia.
- **Corticosteroids:** Not recommended in the routine management of influenza.

#### Antiviral Therapy
Specific antivirals targeting neuraminidase are recommended to ameliorate the illness:
- **Medications:** [[Oseltamivir]] or [[Zanamivir]].
- **Timing:** Most effective when presenting within 48 hours of the onset of flu symptoms.
- **Indications:** Recommended in epidemic situations for children over 12 months with increased vulnerability to infection or those with specific high-risk features.

### Prevention and Prophylaxis
#### General Measures
- Covering the mouth and nose while coughing or sneezing, and frequent hand washing with soap and water.
- Avoidance of crowded gatherings during epidemics and isolation of sick individuals at home.
- Healthcare personnel must use triple-layered masks while managing patients and N95 masks during throat swab collection, suctioning, or intubation.

#### Chemoprophylaxis
- Post-exposure prophylaxis with antivirals is recommended in unimmunized children 13 years and over in specific at-risk groups.
- Routine chemoprophylaxis is no longer recommended for regular household contacts.

#### Immunization
Immunization is the most effective preventive strategy. The vaccine virus strains are updated annually based on circulating strains.
- **Target Population:** Routinely offered annually to all children between 6 months and 5 years of age prior to the influenza season. It is also highly recommended for vulnerable children (e.g., those with [[asthma]], [[congenital heart disease]], diabetes, or renal disease) and pregnant women.
- **Types of Vaccines:**
  - **IIV3 / IIV4:** Inactivated influenza vaccines (trivalent or quadrivalent), administered via IM or intradermal route.
  - **LAIV4:** Live-attenuated influenza vaccine (quadrivalent), administered via intranasal spray. Approved for children >2 years of age.
- **Contraindications for LAIV:** Severe febrile illness, severe nasal congestion, recurrent wheezing/asthma, egg allergy, compromised respiratory function (e.g., neurodevelopmental disorders), current antiviral medication or [[aspirin]] use, and pregnancy.
- **Schedule:** Children aged 6 months to 9 years receiving the vaccine for the first time require 2 doses, 4 weeks apart. Children >9 years require a single annual dose.

*Mnemonic for Influenza Complications: **P**neumonia **M**akes **N**eurology **E**xtremely **M**orbid*
(**P**neumonitis/Pneumonia, **M**yocarditis, **N**ecrotizing **E**ncephalopathy, **M**yositis)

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
