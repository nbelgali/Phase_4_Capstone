import { apiDelete, apiGet, apiPost } from './client'

export interface Item {
  id: number
  name: string
  description: string | null
}

export interface ItemCreate {
  name: string
  description?: string
}

export function listItems() {
  return apiGet<Item[]>('/items')
}

export function createItem(payload: ItemCreate) {
  return apiPost<Item>('/items', payload)
}

export function deleteItem(itemId: number) {
  return apiDelete(`/items/${itemId}`)
}
