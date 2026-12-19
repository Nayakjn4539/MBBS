---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 283
---

### Acute Viral Hepatitis

Acute [[Acute viral Hepatitis|viral hepatitis]] refers to the primary infection and inflammation of the liver caused by hepatotropic viruses. It is characterized by the elevation of transaminases and features of hepatocellular dysfunction.

#### Etiology
The principal causes of viral hepatitis include specific hepatotropic viruses:
*   **Hepatitis A virus (HAV)**: The most common cause of acute viral hepatitis in children.
*   **Hepatitis B virus (HBV)**
*   **[[Hepatitis C|Hepatitis C virus]] (HCV)**
*   **Hepatitis D virus (HDV)**
*   **Hepatitis E virus (HEV)**
*   **Hepatitis G virus (HGV)**

**Other viral agents** that can cause hepatitis as part of a generalized illness include:
*   [[Epstein-Barr virus]] (EBV)
*   [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (CMV)
*   [[Herpes simplex virus]] (HSV)
*   Human parvovirus B19
*   [[Rubella virus]]
*   Coxsackie B virus
*   Yellow fever virus and [[Dengue virus]]

---

#### General Clinical Features
Infection is commonly asymptomatic or subclinical, especially in young children. When symptomatic, the presentation generally follows a pattern:
*   **Prodromal Phase**: Fatigue, low-grade fever, headache, loss of appetite, nausea, vomiting, and abdominal pain.
*   **Icteric Phase**: Appearance of [[jaundice]] with dark urine (containing [[bilirubin]] and urobilinogen). Examination may reveal a mildly enlarged, tender liver and occasionally splenomegaly.

---

#### Specific Viral Hepatitides

##### 1. Hepatitis A (HAV)
*   **Transmission**: Fecal-oral route, commonly through contaminated water or food. Maximum infectivity is in the 2 weeks prior to the onset of jaundice.
*   **Incubation Period**: Approximately 30 days.
*   **Clinical Presentation**: Usually asymptomatic in infants and young children. Older children exhibit the typical prodrome followed by jaundice and pruritus. Serum aminotransferase levels are often 20 to 100 times the upper limit of normal and decrease rapidly within 2-3 weeks.
*   **Complications**: Prolonged or relapsing illness lasting 6-9 months occurs in 15% of cases.
*   **Diagnosis**: Detection of immunoglobulin M antibody to HAV (**IgM anti-HAV**).
*   **Prevention**: Hygiene measures (hand-washing, avoiding uncooked foods/water in endemic areas), hepatitis A immunization, and post-exposure [[Immunoglobulins|immunoglobulin]].

##### 2. Hepatitis B (HBV)
*   **Transmission**: Congenital (vertical transmission from mother to child), blood, sexual contact, and body secretions.
*   **Incubation Period**: 30-180 days.
*   **Pathogenesis**: Hepatic injury is mediated by the host immune response rather than direct viral cytopathy. 
*   **Clinical Presentation**: Prodrome of malaise, fatigue, nausea, and a serum-sickness like illness. **Papular acrodermatitis of childhood** may be the major or only manifestation in infants and young children. This is followed by clinical hepatitis.
*   **Complications**: High risk (90%) of chronic hepatitis B infection with vertical transmission. It can lead to chronic carriage, cirrhosis, and [[hepatocellular carcinoma]]. Severe cases can result in fulminant hepatitis with [[Clotting Factors|coagulopathy]] and [[Urea Cycle|encephalopathy]].
*   **Diagnosis**: Detection of **[[Hepatitis B|HBsAg]]** and **IgM anti-HBc**.
*   **Prevention**: Hepatitis B immunization (especially first dose within 24 hours of birth) and blood precautions.

##### 3. Hepatitis C (HCV)
*   **Transmission**: Primarily blood; sexual and congenital transmission are uncommon/rare.
*   **Clinical Presentation**: Acute infections are mostly asymptomatic or show a modest rise in aminotransferases.
*   **Complications**: Very high rate of progression to chronic hepatitis (70-80%), cirrhosis, and hepatocellular carcinoma.
*   **Treatment**: Response to [[interferon alpha]] and [[ribavirin]] depends on the viral genotype.

##### 4. Hepatitis D (HDV)
*   **Transmission**: Blood and sexual contact.
*   **Pathogenesis**: It is a defective virus that is not pathogenic unless there is a concurrent active hepatitis B infection.
*   **Complications**: Increases the likelihood of chronic carriage, cirrhosis, hepatocellular carcinoma, and fulminant hepatic failure.

##### 5. Hepatitis E (HEV)
*   **Transmission**: Fecal-oral route, often presenting as water-borne epidemics.
*   **Clinical Presentation**: Similar to Hepatitis A.
*   **Complications**: Notably causes severe infection with high mortality (15-20%) in pregnancy.
*   **Diagnosis**: Detection of **anti-HEV IgM**.

##### 6. Hepatitis G (HGV)
*   **Transmission**: Blood, sexual, and congenital.
*   **Significance**: Chronic infection is common but it does not cause [[Chronic Liver Disease|liver disease]] or cirrhosis. It delays the progression of concurrent [[HIV  AIDS\|HIV infection]].

---

#### General Diagnosis and Evaluation
*   **Liver Function Tests (LFTs)**: Markedly elevated [[Alanine transaminase|transaminases]] (ALT and AST), elevated direct bilirubin and indirect bilirubin, and presence of urine urobilinogen.
*   **Coagulation Profile**: Prothrombin time (PT/INR) is critical to monitor for hepatocellular dysfunction and impending fulminant hepatic failure.
*   **Viral Serology**: Specific IgM antibodies (e.g., IgM anti-HAV, IgM anti-HBc, anti-HEV IgM) and antigens (HBsAg) to identify the causative organism.

> [!warning] Diagram Alert
> Flowchart detailing the diagnostic workup of a child presenting with acute jaundice and elevated transaminases, branching into serological tests for Hep A, B, C, and E

---

#### Management
*   **Supportive Care**: Uncomplicated acute viral hepatitis is generally self-limiting. Treatment is supportive, ensuring adequate hydration, nutrition, and rest.
*   **Avoidance of Hepatotoxins**: Medications metabolized by the liver (e.g., paracetamol) should be used with extreme caution.
*   **Monitoring**: Close monitoring for signs of hepatic encephalopathy, bleeding diathesis, or [[Hypoglycemia in neonate|hypoglycemia]] which indicate progression to fulminant hepatic failure.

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
