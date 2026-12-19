---
status: pending
tags: []
subject: Psychiatry
topic: Personality And Related Disorders
up: 171
---

# Detachment

# Detachment in Personality and Related Disorders

**Detachment** is a core pathological personality trait domain representing a profound deficit in interpersonal functioning and emotional expression. In modern psychiatric nosology, particularly within the **Alternative DSM-5 Model for Personality Disorders (Section III)** and the **ICD-11 dimensional model**, Detachment serves as a primary axis to conceptualize and measure personality pathology. 

Functionally, Detachment represents the maladaptive, pathological extreme of the normal personality dimension of **Extraversion** (i.e., Detachment vs. Extraversion). It is primarily defined by the pervasive avoidance of socioemotional experiences, marked withdrawal from interpersonal interactions (ranging from casual daily encounters to intimate relationships), restricted emotional expression, and a significantly limited hedonic capacity (the inability to experience pleasure).

### The Six Trait Facets of Detachment

Under the dimensional model, the broad domain of Detachment is deconstructed into six specific, measurable personality trait facets. 

***Mnemonic to remember the 6 facets of Detachment:*** 
**A WIRD S**oul 
(*Anhedonia, Withdrawal, Intimacy avoidance, Restricted affectivity, Depressivity, Suspiciousness*)

| Trait Facet | Clinical Description |
| --- | --- |
| **A**nhedonia | <ul><li>Profound lack of enjoyment from, engagement in, or energy for life's experiences.</li><li>Deficits in the neurobiological capacity to feel pleasure or take an interest in daily activities.</li></ul> |
| **W**ithdrawal | <ul><li>A strong preference for being alone over being with others.</li><li>Reticence in social situations and active avoidance of social contacts and activities.</li><li>A notable lack of initiation of any social contact.</li></ul> |
| **I**ntimacy Avoidance | <ul><li>Active avoidance of close or romantic relationships.</li><li>Avoidance of deep interpersonal attachments and intimate sexual relationships.</li></ul> |
| **R**estricted Affectivity | <ul><li>Little to no reaction to emotionally arousing situations.</li><li>Constricted emotional experience and expression, presenting clinically as indifference, coldness, and aloofness in typically engaging situations.</li></ul> |
| **D**epressivity | <ul><li>Pervasive feelings of being down, miserable, and/or hopeless.</li><li>Pessimism about the future, pervasive shame or guilt, and feelings of inferior self-worth.</li><li>Associated with thoughts of suicide and suicidal behavior.</li></ul> |
| **S**uspiciousness | <ul><li>Expectations of and heightened sensitivity to signs of interpersonal ill-intent or harm.</li><li>Persistent doubts about the loyalty and fidelity of others, leading to feelings of being mistreated or persecuted.</li></ul> |

### Clinical Presentation in Specific Personality Disorders

Detachment is a cross-cutting trait that manifests in several categorical personality disorders, predominantly localizing to **Cluster A (Odd and Eccentric)** and **Cluster C (Anxious and Fearful)** disorders. 

#### 1. Schizoid Personality Disorder
This is the quintessential disorder of detachment. It is defined as a pervasive pattern of detachment from social relationships combined with a highly restricted range of emotional expression. 
*   **Key Features:** These patients appear cold, aloof, and remarkably indifferent to praise or criticism. They neither desire nor enjoy close relationships, choose solitary jobs (e.g., night shifts), and often have their entire sexual and emotional lives restricted exclusively to fantasy.
*   **Clinical Distinction:** Unlike avoidant individuals who withdraw out of fear, the schizoid patient withdraws out of a profound lack of desire for human interaction. 

#### 2. Schizotypal Personality Disorder
While primarily characterized by cognitive/perceptual distortions (Psychoticism), Schizotypal Personality Disorder heavily features the Detachment domain.
*   **Key Features:** Social and interpersonal deficits marked by acute discomfort with close relationships. 
*   **Detachment Facets Present:** *Restricted affectivity* (stiff, inappropriate interactions), *Withdrawal* (lack of close friends), and *Suspiciousness* (paranoid ideation that prevents them from relaxing in social settings).

#### 3. Avoidant Personality Disorder
This disorder illustrates how detachment traits can be driven by anxiety and hypersensitivity to negative evaluation rather than an absence of social drive.
*   **Key Features:** Social inhibition, profound feelings of inadequacy, and avoidance of occupational/social activities that require interpersonal contact.
*   **Detachment Facets Present:** *Withdrawal*, *Intimacy avoidance*, and *Anhedonia*. These patients desperately crave acceptance but use detachment as a maladaptive defense mechanism to avoid the intense shame and humiliation they anticipate receiving from others.

#### 4. Obsessive-Compulsive Personality Disorder (OCPD)
While primarily a disorder of excessive Disinhibition (i.e., rigid perfectionism), OCPD also incorporates elements of Detachment.
*   **Key Features:** A preoccupation with orderliness, perfectionism, and control at the expense of flexibility and interpersonal openness.
*   **Detachment Facets Present:** *Intimacy avoidance* and *Restricted affectivity*. Patients with OCPD often view relationships as strictly secondary to work and productivity, and they exhibit a constricted, cold emotional experience, heavily utilizing isolation of affect as a defense mechanism. 

### Neurobiological and Temperamental Correlates of Detachment

*   **Reward Dependence Deficits:** From a temperamental standpoint, detachment correlates strongly with low **Reward Dependence**. Individuals low in reward dependence are cold, practical, socially insensitive, and indifferent to social cues and social rewards (which normally act to reinforce interpersonal bonding).
*   **Neurotransmitters:** Dopaminergic and serotonergic systems are heavily implicated in social drive and arousal. Noradrenergic projections from the locus coeruleus and serotonergic projections from the median raphe likely mediate social reward conditioning. Additionally, the neuropeptide **oxytocin** plays a crucial role; plasma oxytocin levels are positively correlated with individual differences in reward dependence and social affiliation, suggesting a deficit in oxytocin signaling may contribute to the profound detachment seen in some personality disorders.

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
