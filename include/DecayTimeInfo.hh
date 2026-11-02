// just a container class so that event action and sensitive detector can talk to each other

#ifndef DecayTimeInfo_h
#define DecayTimeInfo_h 1

#include "G4VUserEventInformation.hh"
#include "G4Types.hh"

class DecayTimeInfo : public G4VUserEventInformation
{
public:
    void SetDecayTime(G4double time)
    {
        decayTime_ = time;
        positronFound_ = true;
    }

    G4bool HasDecayTime() const
    {
        return positronFound_;
    }

    G4double GetDecayTime() const
    {
        return decayTime_;
    }

    void Print() const override {}

private:
    G4double decayTime_ = 0.0;
    G4bool positronFound_ = false;
};

#endif
