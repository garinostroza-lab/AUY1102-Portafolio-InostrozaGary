import Name from '../../../value-object/primitives/StringValueObject/__mocks__/FirstName'

describe('StringValueObject', () => {
  describe('is empty con espacios', () => {
    it('debería considerar vacío un nombre con solo espacios', () => {
      const nombre = new Name('   ')

      expect(nombre.isEmpty()).toBe(true)
    })
  })
})
