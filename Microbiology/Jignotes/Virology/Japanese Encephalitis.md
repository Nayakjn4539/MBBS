---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 220
---

# Japanese Encephalitis

#### Virology and Classification
Japanese Encephalitis Virus (JEV) is a highly neurotropic virus responsible for causing epidemic viral encephalitis. 
*   **Family:** Flaviviridae
*   **Genus:** *[[Dengue|Flavivirus]]*
*   **Genome:** Positive-sense single-stranded RNA
*   **Symmetry:** Icosahedral, enveloped virus

Historically, the disease was first noted in Japan in 1871 and was referred to as "Summer encephalitis". It was named Japanese B encephalitis to clinically distinguish it from Encephalitis A (also known as von Economo disease or encephalitis lethargica) which was endemic during that era. 

#### Epidemiology
*   **Geographical Distribution:** It is the leading cause of viral encephalitis in Asia. In India, it is highly endemic in regions like Northern India, West Bengal, and Kerala.
*   **Iceberg Phenomenon:** Japanese Encephalitis typically exhibits the [[iceberg phenomenon]]. The ratio of clinical cases to subclinical or inapparent infections is extremely low, ranging from 1:300 to 1:1000. 

#### Transmission Cycle and Hosts
The transmission cycle of Japanese Encephalitis is zoonotic, relying heavily on animal reservoirs and mosquito vectors. 

> [!warning] Diagram Alert
> Life cycle and transmission of Japanese Encephalitis showing pigs as amplifier hosts, Ardeid birds as natural hosts, Culex mosquito vectors, and humans as dead-end hosts

| Host Type | Animal/Organism | Role in Transmission |
| :--- | :--- | :--- |
| **Vector** | *Culex mosquitoes* | *[[Japanese Encephalitis\|Culex tritaeniorhynchus]]* is the major vector worldwide and in India. *Culex vishnui* is the second most common vector in India. |
| **Amplifier Host** | Pigs | The virus multiplies exponentially in pigs without causing any clinical manifestations, leading to a high viral load available for mosquitoes. |
| **Natural Reservoir** | Ardeid birds | Water birds (such as herons and egrets) maintain the virus in nature (Bird-Mosquito-Bird cycle). |
| **Accidental Host** | Horses | One of the few animals to become symptomatic; they can develop severe encephalitis. |
| **Dead-end Host** | Humans | Humans do not develop high enough viremia to pass the virus back to mosquitoes. There is no man-to-mosquito-man cycle. |

> **Mnemonic:** To remember the key players in JE transmission, remember **C-P-A-H**:
> **C**ulex (*Vector*)
> **P**igs (*Amplifier*)
> **A**rdeid birds (*Reservoir*)
> **H**umans (*Dead-end*)

#### Clinical Manifestations
The [[Epidemiology of malaria. Add a note on Nation Programme on Malaria#Incubation Period|incubation period]] varies from 5 to 15 days. While the vast majority of infections are subclinical, symptomatic disease progresses through three distinct stages:

1.  **Prodromal Stage**
    *   Presents as an acute or subacute febrile illness lasting 2 to 5 days.
    *   Symptoms include sudden onset of fever, headache, and malaise.
2.  **Acute Encephalitis Stage**
    *   Characterized by severe central nervous system involvement.
    *   Clinical signs include convulsions, behavioral changes, altered sensorium, meningeal signs, and [[paralysis]].
3.  **Late Stage and Sequelae**
    *   This is the convalescent stage. Patients either recover fully or are left with permanent neurological deficits.
    *   The case fatality ratio for symptomatic encephalitis is high, ranging from 20% to 40%.

#### Laboratory Diagnosis
Clinical diagnosis of Japanese Encephalitis is challenging without laboratory confirmation due to its similarity to other causes of [[Acute Bacterial Meningitis|meningoencephalitis]].

*   **Specimen Collection:** [[Cerebrospinal fluid]] (CSF) and blood serum.
*   **Serology (Test of Choice):** Detection of virus-specific IgM antibodies using [[Enzyme-Linked Immunosorbent Assay|ELISA]] (mac-ELISA) in the CSF or serum is the diagnostic gold standard.
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) can be utilized to detect the viral RNA in the CSF, offering a rapid and highly specific diagnosis.

#### Prophylaxis and Prevention
Prevention largely depends on vector control (mosquito eradication) and immunization programs in endemic zones.

**Vaccines Available for Japanese Encephalitis:**
| Vaccine Type | Strain Used | Description |
| :--- | :--- | :--- |
| **Live Attenuated Vaccine** | SA 14-14-2 strain | The most widely used vaccine globally and in Indian national programs, offering strong immunity. |
| **Killed Vaccine** | Kolar strain | An inactivated vaccine cultivated from the Kolar strain (used in India). |
| **Formalin-inactivated Vaccine** | Assorted | Widely used in Central Europe, China, and Japan for active immunization. |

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
