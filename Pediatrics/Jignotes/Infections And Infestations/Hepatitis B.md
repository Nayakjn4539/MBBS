---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 206
---

# Hepatitis B

### Etiology and Epidemiology
Hepatitis B is a viral infection caused by the Hepatitis B virus (HBV), which has a high prevalence globally, particularly in Southeast Asia and parts of Africa. 
*   **Incubation Period:** Ranges from 30 to 180 days, with an average of 90 to 120 days.
*   **Transmission Routes:** 
    *   **Vertical transmission:** Perinatal transmission from an infected mother to her infant, especially if the mother is positive for [[Viral Hepatitis B and C\|Hepatitis B surface antigen]] (HBsAg).
    *   **Horizontal spread:** Parenteral exposure to infected blood, blood products, or contaminated needles.
    *   **Sexual contact** and exposure to body secretions (semen, vaginal fluid, saliva).

*Mnemonic for HBV Transmission*: **4 B's** - **B**lood, **B**irth (perinatal), **B**ody fluids, **B**ed (sexual contact).

### Pathogenesis
The hepatic injury in Hepatitis B is not caused by direct viral cytotoxicity; rather, it is mediated by the [[Listeriosis#Host Immune Response|host immune response]] against the infected [[Bilirubin Metabolism|hepatocytes]]. Failure of the immune system to clear the virus results in chronic HBV infection.

> [!warning] Diagram Alert
> Flowchart detailing the pathogenesis of Hepatitis B, starting from viral entry, immune activation, T-cell mediated hepatocyte destruction, and the pathways leading to either viral clearance or chronic infection

### Clinical Features
Most instances of acute infection in infants and young children are completely asymptomatic or subclinical. When symptomatic, it presents in distinct phases:

*   **Prodromal Phase:** Consists of malaise, fatigue, anorexia, nausea, and low-grade fever. A serum sickness-like illness can also occur. 
*   **Cutaneous Manifestations:** Papular acrodermatitis of childhood (Gianotti-Crosti syndrome) may be the major or only clinical manifestation in infants and young children.
*   **Icteric Phase:** Develops within a week or two of the prodrome. Features include [[jaundice]], pruritus, dark urine (containing bilirubin), and clay-colored stools. Clinical examination usually reveals mild [[Chronic Liver Disease|hepatomegaly]], liver tenderness, and occasionally mild splenomegaly.
*   **Fulminant Hepatitis:** A severe, acute presentation characterized by massive hepatic necrosis, leading to [[Clotting Factors|coagulopathy]] and hepatic encephalopathy.
*   **Chronic Hepatitis B:** Defined by the persistence of [[Hepatitis B|HBsAg]] for more than 6 months. The risk of developing chronic infection is inversely proportional to age: >90% in infants infected at birth or in the first year of life, and 30% in children exposed at ages 1-5 years. It is often completely asymptomatic but carries a high risk for late-stage complications. 

### Diagnosis and Laboratory Findings
Diagnosis relies on biochemical evidence of liver injury and specific serologic markers.
*   **Liver Enzymes:** [[Alanine transaminase]] (ALT) and [[aspartate transaminase]] (AST) are markedly elevated during the acute phase and slowly decrease to normal. 

#### Serological Markers of Hepatitis B
| Serologic Marker | Clinical Significance |
| :--- | :--- |
| **Hepatitis B surface antigen (HBsAg)** | Indicates active infection (acute or chronic). Persistence >6 months confirms chronic HBV infection. |
| **Antibody to hepatitis B core antigen (anti-HBc)** | IgM anti-HBc indicates acute infection; IgG indicates past or chronic infection. |
| **Hepatitis B e antigen (HBeAg)** | Indicates active viral replication and high infectivity. |
| **Antibody to hepatitis B surface antigen (anti-HBs)** | Indicates immunity due to resolved past infection or successful Hepatitis B immunization. |

### Complications
*   Chronic carriage and Chronic hepatitis.
*   Liver cirrhosis and [[Portal hypertension]].
*   [[Hepatocellular carcinoma]].
*   Immune complex disease.
*   Concurrent infection with Hepatitis D virus (HDV) makes chronic HBV infection more likely and can lead to severe fulminant hepatic failure.

### Management
**Acute Hepatitis B**
*   Treatment is primarily [[Missed Miscarriage#Supportive Care|supportive care]] consisting of hydration, adequate nutrition, and rest. Most patients recover fully. 
*   Avoid hepatotoxic drugs.

**Chronic Hepatitis B**
*   **Antiviral Therapy:** [[Interferon alpha]] (3-10 million units/m2 subcutaneously thrice a week for 24 weeks) or Pegylated interferon (180 Âµg/m2 weekly).
*   **Nucleoside Analogues:** Medications such as [[Lamivudine]] have been used to inhibit viral reverse transcriptase and suppress replication.
*   **Surgical:** Liver transplantation is a rare indication reserved for children with end-stage liver disease or fulminant failure.

### Prevention and Prophylaxis
**Immunization Schedule**
*   The [[Hepatitis B vaccine]] is a killed subunit vaccine.
*   **Dose and Route:** 0.5 mL administered via deep intramuscular (IM) injection in the anterolateral thigh.
*   **Schedule:** The first dose is given at birth (within 24 hours), followed by doses at 6, 10, and 14 weeks of age (often incorporated into the [[pentavalent vaccine]] or hexavalent vaccine).

**Post-exposure Prophylaxis and High-Risk Groups**
*   Screening all at-risk pregnant mothers is critical.
*   Infants born to HBsAg-positive mothers must receive the first dose of the Hepatitis B vaccine within 24 hours of birth, accompanied by Hepatitis B immunoglobulin (HBIG) at a dose of 0.06 mL/kg IM (maximum 3-5 mL) within 7 days of exposure.
*   Vaccination is strongly recommended for travelers to endemic areas, healthcare workers, children with [[chronic kidney disease]] or chronic liver disease, patients receiving frequent blood transfusions, and household contacts of infected individuals.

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
