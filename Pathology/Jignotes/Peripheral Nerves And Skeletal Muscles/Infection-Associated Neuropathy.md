---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 997
---

# Infection-Associated Neuropathy

### Leprous Neuropathy (Hansen's Disease)
Peripheral nerve involvement is a hallmark of infection by *[[Mycobacterium leprae]]*, which has a unique predilection for the cooler parts of the body (such as the skin and peripheral nerves). The pattern of nerve damage varies heavily depending on the host's immune response:

*   **Tuberculoid Leprosy (Paucibacillary):** 
    *   Characterized by a strong T-cell mediated immune response.
    *   **Pathology:** Shows severe perineural inflammation primarily composed of lymphocytes and epithelioid cell granulomas. Nerves become enclosed within these granulomatous reactions, and small peripheral nerve twigs are completely destroyed.
    *   **Clinical Effects:** Results in asymmetrical skin anesthesia, along with skin and muscle atrophy. The sensory and motor loss frequently leads to contractures, paralyses, and the autoamputation of fingers or toes due to unperceived trauma. Involvement of the facial nerve can result in eyelid paralysis, leading to keratitis and corneal ulcerations.
*   **Lepromatous Leprosy (Multibacillary):** 
    *   Characterized by a depressed cell-mediated immune response and an unhindered, high bacterial load.
    *   **Pathology:** Peripheral nerves (especially the ulnar and peroneal nerves where they approach the skin surface) are symmetrically invaded by mycobacteria. There is minimal inflammation, but the nerves are heavily infiltrated by foamy macrophages known as lepra cells (or Virchow cells) that are packed with acid-fast bacilli.
    *   **Clinical Effects:** Leads to symmetrical, widespread loss of sensation and trophic changes in the hands and feet. 

> [!warning] Diagram Alert
> flowchart showing the spectrum of leprosy from tuberculoid (strong cell-mediated immunity, granulomatous nerve destruction) to lepromatous (poor immunity, massive bacterial nerve invasion by lepra cells)

### Varicella-Zoster Virus (VZV) Neuropathy
*[[Varicella-zoster virus]]* (VZV) initially causes chickenpox and subsequently establishes a latent infection within the neurons and supporting satellite cells of the dorsal root ganglia and trigeminal ganglia.
*   **Pathogenesis of Reactivation:** When reactivated (often due to aging or immunosuppression), the virus travels along the sensory axons to the corresponding dermatome, causing Shingles (Herpes Zoster). 
*   **Pathology:** The affected sensory ganglia exhibit a dense mononuclear inflammatory infiltrate, neuronal necrosis, and characteristic herpetic intranuclear inclusions (Cowdry type A) within the neurons and supporting cells.
*   **Clinical Features:** Patients develop a vesicular skin rash that is typically accompanied by intense itching, burning, or sharp pain due to the underlying radiculoneuritis. 
*   **Ramsay Hunt Syndrome:** A specific variant where VZV involves the geniculate nucleus, leading to severe facial nerve paralysis.

### HIV-Associated Neuropathy
Neurologic manifestations occur in the vast majority of patients with HIV/AIDS, and the peripheral nervous system is frequently affected.
*   **Incidence:** Peripheral neuropathy is extremely common, occurring in up to 70% of patients with AIDS.
*   **Clinical Significance:** It can present as the sole or earliest manifestation of HIV infection.
*   **Mechanism:** While HIV does not directly infect the neurons themselves, the neurologic deficit is largely mediated by indirect damage. It is driven by viral products (like gp120) and soluble neurotoxic inflammatory factors (e.g., IL-1, TNF, IL-6) released by HIV-infected macrophages and microglia.

### Lyme Disease (Neuroborreliosis)
Lyme disease is caused by the tick-borne spirochete *[[Borrelia burgdorferi]]*.
*   **Pathogenesis:** During the early disseminated stage of the disease, the spirochetes spread hematogenously throughout the body from the site of the initial tick bite.
*   **Neurologic Manifestations:** Involvement of the peripheral nervous system typically presents as polyneuropathies and cranial nerve palsies. A classic presentation is bilateral facial nerve palsy. This is often accompanied by aseptic meningitis, encephalopathy, and migratory joint pain. 

### Diphtheritic Neuropathy
Caused by the gram-positive rod *[[Corynebacterium diphtheriae]]*. 
*   **Pathogenesis:** While the bacteria remain localized to mucosal surfaces (like the oropharynx or respiratory tract), they secrete a potent phage-encoded A-B exotoxin into the bloodstream. This toxin catalyzes the ADP-ribosylation of elongation factor-2 (EF-2), halting host cell protein synthesis.
*   **Neurologic Effects:** The systemic circulation of the toxin leads to toxic damage of peripheral nerves (causing demyelinating neuropathy and paralysis) as well as the heart, resulting in diphtheritic myocarditis. 

### Post-Infectious Immune-Mediated Neuropathy (Guillain-Barré Syndrome)
Certain infections can trigger a secondary autoimmune attack on the peripheral nerves, classically seen in [[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy|Guillain-Barré syndrome]].
*   **Pathogenesis:** This acute, severe, and progressive demyelinating polyradiculoneuropathy frequently follows acute viral or bacterial infections. For instance, it is a known neurological complication of infectious mononucleosis caused by the *[[Epstein-Barr virus]]*.
*   **Laboratory Diagnosis:** A hallmark diagnostic feature is the finding of albuminocytologic dissociation in the cerebrospinal fluid (CSF), characterized by elevated CSF proteins without a significant corresponding increase in the white blood cell count.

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
