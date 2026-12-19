---
status: pending
tags: []
subject: Microbiology
topic: Hepatobiliary Infections
up: 534
---
# Hepatitis E

Hepatitis E virus (HEV) is an enterically transmitted, waterborne pathogen that is the primary causative agent of non-A, non-B hepatitis in developing countries. It shares clinical similarities with [[Hepatitis A]] but has distinct virological and epidemiological characteristics, particularly its severe impact on pregnant women.

#### Virology and Morphology
*   **Family:** Hepeviridae (formerly classified under or considered similar to Caliciviridae)
*   **Genus:** Hepevirus
*   **Genome:** Positive-sense, single-stranded RNA (ssRNA)
*   **Structure:** Icosahedral nucleocapsid, non-enveloped.
*   **Size:** 30–32 nm in diameter.
*   **Stability:** Heat-stable, ether-sensitive, and acid-sensitive.

> [!warning] Diagram Alert
> Structure of Hepatitis E virion showcasing the icosahedral capsid and single-stranded RNA genome

#### Epidemiology and Transmission
*   **Transmission Route:** Predominantly the fecal-oral route, most commonly via fecally contaminated water supplies (waterborne).
*   **Prevalence:** Causes large epidemics in developing countries (Asia, Africa, Central America). 
*   **Target Demographic:** Peak incidence occurs in young adults (typically 20–40 years of age).
*   **Carrier State:** None. The virus does not establish chronic infection or a persistent carrier state.

#### Clinical Manifestations
The clinical presentation of Hepatitis E is typically an acute, self-limiting illness indistinguishable from other forms of [[acute viral hepatitis]].

*   **Incubation Period:** 14–60 days (Average of 40 days).
*   **Onset:** Abrupt.
*   **Symptoms:** Fever, malaise, anorexia, nausea, vomiting, followed by [[jaundice]] and dark urine.
*   **Prognosis in General Population:** Complete recovery is the rule. The general mortality rate is low (1–2%).
*   **Prognosis in Pregnancy:** HEV is uniquely dangerous during pregnancy. Infection in pregnant women—especially in the third trimester—carries a high risk of fulminant hepatitis (acute liver failure), with a mortality rate escalating to 20–40%. Death can result rapidly from visceral organ necrosis and liver failure.

**Mnemonic for Hepatitis E:**
Remember the **5 E's** of Hepatitis E:
*   **E**nteric transmission (fecal-oral route)
*   **E**pidemics (waterborne outbreaks in developing countries)
*   **E**xpectant mothers (high mortality rate in pregnancy)
*   No **E**nvelope (non-enveloped virus)
*   **E**liminated completely (acute only; no chronic state)

#### Laboratory Diagnosis
Diagnosis of HEV cannot be made solely on clinical grounds and relies on specific serological and molecular markers.

| Diagnostic Method | Target/Marker | Interpretation |
| :--- | :--- | :--- |
| **Serology (ELISA/Rapid Tests)** | IgM anti-HEV | Indicates acute or recent HEV infection. |
| **Serology (ELISA)** | IgG anti-HEV | Indicates past infection and recovery. |
| **Molecular Diagnostics** | Viral RNA | Detected in feces or serum via [[Dengue\|RT-PCR]] (Reverse transcription polymerase chain reaction); confirms active infection and is useful in epidemiological outbreak tracing. |
| **Biochemical Tests** | Liver enzymes (AST/ALT), [[Bilirubin]] | Non-specific indicators of hepatocyte injury and cholestasis. |

#### Treatment and Prevention
*   **Treatment:** 
    *   No specific antiviral therapy is universally available or required for typical cases. 
    *   Management is strictly supportive, focusing on fluid and electrolyte replacement and symptomatic care.
*   **Prevention:**
    *   **Sanitation:** The most critical preventive measure is avoiding fecal contamination of food and water supplies (e.g., proper sewage disposal, boiling drinking water).
    *   **Vaccination:** A recombinant Hepatitis E vaccine (HEV 239) has been developed and is licensed exclusively in China. It is not currently available in the United States or globally.
    *   **Prophylaxis:** Unlike Hepatitis A, immune globulin preparations have not proven effective for post-exposure prophylaxis.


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
