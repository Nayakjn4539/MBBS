---
status: pending
tags: []
subject: Pathology
topic: Latent Viral Infections
up: 270
---

# Varicella Zoster Virus Infections

### Overview of Varicella Zoster Virus (VZV)

Varicella Zoster Virus (VZV) is an encapsulated, double-stranded DNA virus belonging to the alpha-group of the Herpesvirus family. VZV causes two distinct clinical entities depending on the immune status and prior exposure of the host:
1. **[[Chickenpox]] (Varicella):** The acute primary infection occurring predominantly in non-immune individuals, usually children.
2. **[[Shingles]] (Herpes Zoster):** The reactivation of the latent virus, occurring primarily in adults and immunocompromised individuals.

> [!warning] Diagram Alert
> flowchart showing the life cycle of VZV from initial respiratory transmission to primary chickenpox infection, establishment of latency in sensory ganglia, and subsequent reactivation as shingles

### Pathogenesis and Transmission

The pathogenesis of VZV involves distinct stages from acute infection to latency and eventual reactivation:

*   **Primary Infection:**
    *   **Transmission:** Occurs in an epidemic fashion via respiratory aerosols or direct contact with infectious lesions.
    *   **Multiplication & Spread:** The virus initially infects and multiplies in the [[nasopharynx]] and upper respiratory epithelial cells. 
    *   **Viremia:** Following local replication, the virus enters the bloodstream (hematogenous dissemination), leading to systemic symptoms and widespread vesicular skin lesions.
*   **Establishment of Latency:**
    *   Like other herpesviruses, VZV evades complete immune clearance.
    *   It travels retrogradely along sensory nerves to establish a latent infection within the neurons and surrounding satellite cells of the sensory ganglia (most commonly the dorsal root ganglia and trigeminal ganglia).
*   **Reactivation:**
    *   Usually occurs decades later due to waning cellular immunity (e.g., aging, immunosuppressive therapy, stress).
    *   The virus travels anterogradely down the sensory nerve to the skin, causing a painful, unilateral vesicular eruption restricted to one or more [[dermatomes]].

### Clinicopathological Features

The clinical manifestations and progression differ significantly between primary infection and reactivation. 

| Feature | Chickenpox (Varicella) | Shingles (Herpes Zoster) |
| :--- | :--- | :--- |
| **Host** | Non-immune individuals (mostly children) | Previously infected individuals (elderly, immunocompromised) |
| **Lesion Distribution** | Widespread, generalized; prominent on face and upper trunk | Localized, unilateral; restricted to specific dermatomes |
| **Lesion Evolution** | Maculopapular rash $\rightarrow$ vesicles $\rightarrow$ rupture $\rightarrow$ scab formation | Grouped vesicles on an erythematous base |
| **Associated Symptoms** | Fever, malaise, anorexia | Intense itching, burning, sharp pain (radiculoneuritis) |
| **Recurrence** | Does not recur (confers immunity) | May recur in severely immunocompromised patients |

### Histopathology and Morphology

The microscopic hallmarks of VZV infection are critical for pathological diagnosis:
*   **Skin Lesions:** Intraepithelial vesicles (blisters) form due to intracellular edema and ballooning degeneration of epidermal cells.
*   **Ganglionic Lesions (during Shingles):**
    *   Dense, predominantly mononuclear infiltrate consisting of lymphocytes and macrophages.
    *   Prominent ganglion cell necrosis and associated inflammation in the affected sensory ganglia.
    *   **Viral Inclusions:** Herpetic intranuclear inclusions (similar to Cowdry Type A inclusions seen in HSV) are observed within neurons and their supporting satellite cells. 

> [!warning] Diagram Alert
> microscopic illustration of dorsal root ganglion infected with VZV showing ganglion cell necrosis, mononuclear infiltrate, and herpetic intranuclear inclusions

### Complications

While often self-limiting in healthy individuals, VZV can lead to severe and life-threatening complications, particularly in adults and the immunocompromised:
*   **Neurological:** 
    *   [[Arboviral Encephalitis|Encephalitis]] and transverse myelitis.
    *   Patients with inherited TLR3 mutations have a significantly increased risk for VZV encephalitis.
    *   **Ramsay Hunt syndrome:** A specific manifestation caused by involvement of the geniculate nucleus, leading to ipsilateral facial paralysis and vesicles in the ear.
*   **Pulmonary:** Interstitial pneumonia (can be severe in adults).
*   **Systemic:** Hepatitis, carditis, [[orchitis]], [[arthritis]], and widespread necrotizing visceral lesions.
*   **Vascular:** VZV-associated vasculopathy can cause ischemic damage and strokes.

### Laboratory Diagnosis

Diagnosis is often made clinically based on the characteristic rash, but laboratory confirmation is necessary in atypical or severe cases:
*   **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR):** The most sensitive and specific method for detecting VZV DNA in blood, cerebrospinal fluid (CSF), or vesicular fluid.
*   **Antigen Detection:** Direct fluorescent antibody (DFA) testing detects viral antigens in cells scraped from superficial vesicular lesions.
*   **Viral culture:** Less commonly used due to the slow growth rate of the virus in vitro.
*   **Serology:** Useful for determining immune status (IgG) rather than diagnosing acute flares.

### Mnemonic for VZV Characteristics
To remember the key characteristics of Varicella Zoster Virus, use the mnemonic **VZV**:
*   **V** - **V**esicular rash (Starts as maculopapular, progresses to vesicles and scabs)
*   **Z** - **Z**oster reactivation (Travels down sensory nerves to specific dermatomes)
*   **V** - **V**iral intranuclear inclusions (Diagnostic histopathological feature in infected cells)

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
