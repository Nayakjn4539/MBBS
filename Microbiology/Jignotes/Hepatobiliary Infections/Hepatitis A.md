---
status: pending
tags: []
subject: Microbiology
topic: Hepatobiliary Infections
up: 530
---

# Hepatitis A

### Virology and Classification

Hepatitis A virus (HAV) is a hepatotropic virus responsible for causing infectious hepatitis. 
*   **Family:** Picornaviridae 
*   **Genus:** Hepatovirus (formerly classified as [[Hepatitis A|Enterovirus 72]])
*   **Genome:** Contains a single-stranded positive-sense RNA genome
*   **Morphology:** It is a small, non-enveloped virus with icosahedral symmetry measuring 27–40 nm in diameter.
*   **Stability:** Highly stable. It is a heat-stable virus and an acid-stable virus, which allows it to survive the acidic environment of the stomach. It is also resistant to ether.

> [!warning] Diagram Alert
> morphological structure of Hepatitis A virus showing the non-enveloped icosahedral capsid and single-stranded RNA genome

### Epidemiology and Transmission

*   **Transmission Route:** Infection is acquired primarily via the fecal-oral route.
*   **Sources of Infection:** Ingestion of contaminated food or water. A classic source of infection is the consumption of raw or uncooked shellfish (e.g., oysters) harvested from sewage-contaminated waters.
*   **Risk Factors:** Endemic in developing countries with poor sanitation. Outbreaks often occur in closed environments, schools, and among travelers visiting highly endemic regions.
*   **Age Group:** Most commonly affects children and young adults. In children, the infection is often an asymptomatic infection.

### Pathogenesis

1.  **Entry and Primary Replication:** Following ingestion, the virus replicates locally in the [[oropharynx]] and the intestinal epithelium.
2.  **Viremia:** The virus then enters the bloodstream, resulting in a transient viremia.
3.  **Hepatic Infection:** The virus reaches its primary target organ, the liver. The main site of replication is the [[Bilirubin Metabolism|hepatocyte]].
4.  **Tissue Damage:** Viral replication results in severe cytopathology. The destruction of liver cells is largely mediated by the host's immune response, specifically the attack by cytotoxic T lymphocytes on infected cells. 
5.  **Shedding:** High concentrations of the virus are excreted in the [[bile]] and subsequently shed in the feces, making the patient highly infectious during the late incubation and early symptomatic phases.

### Clinical Manifestations

The disease course of Hepatitis A is typically acute and self-limiting. *HAV does not cause chronic hepatitis or a carrier state.*

*   **Incubation Period:** Ranges from 15 to 45 days (average of 30 days).
*   **Pre-icteric Phase:** Characterized by an abrupt onset of nonspecific symptoms.
    *   [[Fever]]
    *   Malaise and fatigue
    *   Anorexia (loss of appetite)
    *   Nausea and vomiting
    *   Right upper quadrant [[Chronic abdominal pain|abdominal pain]]
*   **Icteric Phase:** Characterized by the onset of clinical [[jaundice]].
    *   Dark urine (due to bilirubinuria)
    *   Yellowish discoloration of the [[sclera]], mucous membranes, and skin
    *   Hepatomegaly (enlarged, tender liver)
*   **Complications:** While 98% of cases undergo complete recovery, rare complications include:
    *   **Fulminant hepatitis:** Extensive liver necrosis leading to hepatic failure and [[Urea Cycle|encephalopathy]] (occurs in ~0.1% of cases).
    *   **Relapsing hepatitis:** Symptoms may recur weeks to months after apparent recovery.
    *   **Cholestatic hepatitis:** Protracted jaundice and pruritus.

**Mnemonic for Hepatitis A:** 
**A**cute, **A**limentary (fecal-oral), **A**brupt onset, and **A**bsolutely no chronicity.

### Laboratory Diagnosis

Diagnosis is established through a combination of clinical suspicion, [[liver function tests]], and specific serology.

#### 1. Non-Specific Findings
*   Elevated liver enzymes (markedly elevated alanine aminotransferase and aspartate aminotransferase).
*   Elevated [[Bilirubin|serum bilirubin]].

#### 2. Specific Serological Markers
Demonstration of specific antibodies using an [[enzyme-linked immunosorbent assay]] (ELISA) is the mainstay of diagnosis.

| Serological Marker | Interpretation | Clinical Significance |
| :--- | :--- | :--- |
| **Anti-HAV IgM** | Positive | Indicates **acute infection**. It peaks about 2 weeks after the elevation of liver enzymes and disappears within 3–6 months. |
| **Anti-HAV IgG** | Positive (with IgM negative) | Indicates **past infection** or successful **[[Rubella and CRS#Vaccination\|vaccination]]**. It appears a week after IgM and persists for decades, conferring lifelong immunity. |

#### 3. Virus/Antigen Detection
*   **HAV antigen** can be detected in stool samples using ELISA from 2 weeks before to 2 weeks after the onset of jaundice.
*   **Immunoelectron microscopy** can visualize viral particles in feces, bile, or [[blood]].

> [!warning] Diagram Alert
> graph charting the clinical course of Hepatitis A infection, showing the timeline of viral shedding in stool, elevation of liver enzymes, and the appearance of anti-HAV IgM and IgG antibodies over weeks

### Treatment and Prevention

#### Treatment
*   There is no specific [[Influenza#Antiviral Therapy|antiviral therapy]] available for HAV. 
*   Treatment is purely supportive and symptomatic, focusing on fluid replacement, electrolyte balance, and rest.

#### Prevention
*   **General Measures:** Improved sanitation, proper waste disposal, and strict [[hand hygiene]].
*   **Passive Immunization:** Administration of pooled human gammaglobulin (immune globulin) can provide temporary [[passive immunity]]. It is utilized primarily for [[Measles containing vaccine#Post-Exposure Prophylaxis|post-exposure prophylaxis]] in susceptible contacts.
*   **Active Immunization:** 
    *   A formalin-inactivated whole virus vaccine (e.g., Havrix) is highly effective. 
    *   Given via intramuscular injection.
    *   Recommended for children over 1 year of age, travelers to endemic areas, and high-risk individuals.
    *   A combination vaccine (Twinrix) is also available, which protects against both Hepatitis A virus and Hepatitis B virus.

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
