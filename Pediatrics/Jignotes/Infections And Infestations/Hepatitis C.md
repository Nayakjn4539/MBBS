---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 207
---

# Hepatitis C

#### Etiology and Epidemiology
*   Caused by the [[Hepatitis C|Hepatitis C virus]] (HCV).
*   HCV is the predominant cause of transfusion-associated non-A, non-B hepatitis globally.
*   Since the introduction of screening for blood donors for the antibody to HCV (anti-HCV), the risk of acquiring HCV from a [[Cross Matching and Principles of Blood Transfusion|blood transfusion]] has significantly diminished.
*   The proportion of cases associated with intravenous drug abuse has increased.

#### Transmission
*   **[[Blood]]**: The primary mode of transmission is via contact with infected blood. This includes exposure to infected blood products and contaminated needles. In children, exposure to blood products remains a consistent risk factor.
*   **Congenital transmission (Vertical Transmission)**: Transmission from mother to child is rare, with vertical transmission rates reported to be low (approximately 7%).
*   **Sexual transmission**: Considered uncommon.

#### Incubation Period
*   The [[Epidemiology of malaria. Add a note on Nation Programme on Malaria#Incubation Period|incubation period]] for post-transfusion HCV infection ranges from 2 to 26 weeks.

#### Clinical Features
*   **Acute Infection**: 
    *   Many acute HCV infections are clinically asymptomatic.
    *   Patients who become icteric (develop [[jaundice]]) typically show a modest rise in aminotransferase levels.
    *   When symptomatic, patients may present with features of acute hepatitis such as anorexia, malaise, fatigue, and [[Chronic abdominal pain|abdominal pain]].
*   **Chronic Infection**: 
    *   Progression to chronicity is very common, developing in 70-80% of infected individuals.
    *   In most instances, chronic HCV infection remains asymptomatic for long periods.

#### Complications
*   Chronic hepatitis
*   Chronic carriage
*   [[Chronic Liver Disease|Cirrhosis]]
*   [[Hepatocellular carcinoma]]

#### Diagnosis
*   Screening relies on the detection of the antibody to HCV (anti-HCV) in the patient's serum. 

#### Treatment
*   **Acute HCV Infection**: Currently, there are no widely accepted recommendations for the specific treatment of acute HCV infection in children.
*   **Chronic HCV Infection**: 
    *   [[Interferon alpha]] has historically been used with some success in managing chronic hepatitis C infection.
    *   The response to combination treatment utilizing interferon alpha and [[ribavirin]] is highly dependent on the specific viral genotype, with response rates varying between 50% and 90%. 
    *   A poor response to therapy is strongly associated with the continued development of chronic hepatitis.

#### Prevention
*   **Blood precautions**: Prevention primarily involves avoiding exposure to infected blood and body fluids. This includes the avoidance of contaminated needles, infected blood products, and an infected person's personal items (such as toothbrushes, razors, or nail clippers).
*   There is currently no vaccine available for the prevention of Hepatitis C.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
